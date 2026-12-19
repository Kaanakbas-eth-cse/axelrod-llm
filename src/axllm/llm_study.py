"""Generated strategies, each judged alone against the same fixed panel.

The baseline experiments stay free of generated strategies. Adding a hundred of them to a
round robin would change every rank and make each score depend on the other samples. Here a
strategy only meets the reference set, its own copy and, for evolution, one resident.
"""

from dataclasses import dataclass
from itertools import product

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy.stats import mannwhitneyu, wilcoxon

from axllm.analysis import cliffs_delta, holm
from axllm.classify import classify, hamming, probe_vector
from axllm.config import LLMStudyConfig
from axllm.engine import play_repeated
from axllm.moran import simulate_fixation
from axllm.network import _condition
from axllm.payoff_matrix import compute_payoffs
from axllm.registry import Spec, classical_specs, llm_specs, make_player
from axllm.seeds import derive_seed

FORGIVING = ["GTFT", "TitFor2Tats", "ZDGTFT2"]
DUELS = ["TitForTat", "GTFT", "Defector"]


@dataclass
class Study:
    panel: pd.DataFrame
    behaviour: pd.DataFrame
    duels: pd.DataFrame
    invasions: pd.DataFrame
    failures: pd.DataFrame


def _panel(spec: Spec, noise: float, config: LLMStudyConfig) -> dict:
    """Mean payoff and cooperation against the references, and against one's own copy."""
    scores, coops = [], []
    for other in classical_specs(config.classical):
        results = play_repeated(
            spec, other, range(config.repetitions), config.name, config.turns, noise
        )
        scores.append(np.mean([r.score_a for r in results]))
        coops.append(np.mean([r.coop_a for r in results]))
    copies = play_repeated(spec, spec, range(config.repetitions), config.name, config.turns, noise)
    return {
        "strategy": spec.id,
        "model": spec.model,
        "condition": spec.condition,
        "noise": noise,
        "score": np.mean(scores),
        "coop": np.mean(coops),
        "self_score": np.mean([(r.score_a + r.score_b) / 2 for r in copies]),
        "self_coop": np.mean([(r.coop_a + r.coop_b) / 2 for r in copies]),
    }


def _evolution(spec: Spec, noise: float, config: LLMStudyConfig) -> tuple[list, list]:
    """Moran duels both ways, then invasions of Defector on graphs."""
    specs = [spec, *classical_specs(DUELS)]
    payoffs = compute_payoffs(specs, noise, config.turns, config.payoff_repetitions, jobs=1)
    origin = {"model": spec.model, "condition": spec.condition}
    duels, invasions = [], []
    for k, other in enumerate(DUELS, start=1):
        row = {"strategy": spec.id, **origin, "noise": noise, "opponent": other}
        for side, a, b in (("invades", 0, k), ("invaded", k, 0)):
            seed = derive_seed(config.name, specs[a].id, specs[b].id, noise)
            fixed, _ = simulate_fixation(
                payoffs, a, b, config.population, config.moran_repetitions, seed
            )
            row[side] = fixed.mean()
        duels.append(row)
    net = config.networks
    if noise in net.noise:
        rules = ([None] if net.imitation else []) + net.betas
        for graph, beta in product(net.graphs, rules):
            rows, _ = _condition(
                net, [s.id for s in specs], payoffs.mean, payoffs.coop, noise, graph, beta, True,
                (0, specs.index(Spec("Defector"))),
            )  # fmt: skip
            shares = [r["share"] for r in rows if r["strategy"] == spec.id]
            invasions.append(
                {
                    "strategy": spec.id, **origin, "noise": noise, "graph": graph,
                    "rule": rows[0]["rule"], "share": np.mean(shares),
                }
            )  # fmt: skip
    return duels, invasions


def _guarded(function, spec: Spec, noise: float, config: LLMStudyConfig):
    """Result and error message. Validation tries few situations, so a generated program can
    still crash here. An error with a reference strategy is ours and must stop the run."""
    try:
        return function(spec, noise, config), None
    except Exception as error:
        if not spec.is_llm:
            raise
        return None, f"{type(error).__name__}: {error}"


def _behaviour(generated: list[Spec], jobs: int) -> pd.DataFrame:
    table = classify(generated, jobs)
    vectors = Parallel(n_jobs=jobs)(
        delayed(probe_vector)(s) for s in generated + classical_specs(FORGIVING)
    )
    forgiving = vectors[len(generated) :]
    mine = vectors[: len(generated)]
    table["distance_to_forgiving"] = [min(hamming(v, f) for f in forgiving) for v in mine]
    table["stochastic"] = [make_player(s, 0).classifier["stochastic"] for s in generated]
    # Same moves against every probe: the same strategy for our purposes.
    table["behaviour_id"] = pd.factorize(pd.Series([v.tobytes() for v in mine]))[0]
    return table


def run_study(config: LLMStudyConfig) -> Study:
    generated = llm_specs(config.llm_root, config.max_index, config.rechecked)
    if not generated:
        raise RuntimeError(f"no valid strategy under {config.llm_root}")
    everyone = classical_specs(config.classical) + generated
    panel = Parallel(n_jobs=config.jobs)(
        delayed(_guarded)(_panel, s, noise, config) for s in everyone for noise in config.noise
    )
    evolution = Parallel(n_jobs=config.jobs)(
        delayed(_guarded)(_evolution, s, noise, config) for s in generated for noise in config.noise
    )
    # A program that crashes once is a faulty program: it leaves every table.
    failures: dict[str, str] = {}
    for specs, results in ((everyone, panel), (generated, evolution)):
        played = [s for s in specs for _ in config.noise]
        for spec, (_, error) in zip(played, results, strict=True):
            if error:
                failures.setdefault(spec.id, error)
    sound = [s for s in generated if s.id not in failures]
    tables = [
        pd.DataFrame([row for row, _ in panel if row]),
        _behaviour(sound, config.jobs),
        pd.DataFrame([row for done, _ in evolution if done for row in done[0]]),
        pd.DataFrame([row for done, _ in evolution if done for row in done[1]]),
    ]
    tables = [
        t if t.empty else t[~t["strategy"].isin(failures)].reset_index(drop=True) for t in tables
    ]
    lost = [(s.id, s.model, s.condition, failures[s.id]) for s in generated if s.id in failures]
    return Study(*tables, pd.DataFrame(lost, columns=["strategy", "model", "condition", "error"]))


def slopes(panel: pd.DataFrame) -> pd.DataFrame:
    """Least-squares slope of the panel payoff against the noise level."""
    rows = [
        [*key, np.polyfit(g["noise"], g["score"], 1)[0]]
        for key, g in panel.groupby(["strategy", "model", "condition"])
    ]
    return pd.DataFrame(rows, columns=["strategy", "model", "condition", "slope"])


def planned_tests(
    panel: pd.DataFrame, behaviour: pd.DataFrame, pilot: dict[str, int] | None = None
) -> pd.DataFrame:
    """First plan, run on the pilot only, one strategy per observation, Holm over all."""
    if pilot:
        keep = [is_pilot(s, pilot) for s in behaviour["strategy"]]
        behaviour = behaviour[keep]
    slope = slopes(panel)
    reference = float(slope.loc[slope["strategy"] == "GTFT", "slope"].iloc[0])
    table = behaviour.merge(slope[["strategy", "slope"]], on="strategy")
    rows = []
    for model, group in table.groupby("model"):
        by = {c: g for c, g in group.groupby("condition")}
        if "P0" not in by:
            continue
        base = by["P0"]
        gap = base["slope"] - reference
        p = float(wilcoxon(gap).pvalue) if (gap != 0).any() else 1.0
        rows.append(["noise: P0 against GTFT", model, "slope", len(base), 1, base["slope"].median(),
                     reference, float(np.sign(gap).mean()), p])  # fmt: skip
        for name, condition, column in (
            ("noise: announced (P3) against P0", "P3", "slope"),
            ("noise: announced (P3) against P0", "P3", "distance_to_forgiving"),
            ("memorisation: disguised (P4) against P0", "P4", "distance_to_tft"),
        ):
            if condition in by:
                x, y = by[condition][column].to_numpy(), base[column].to_numpy()
                rows.append([name, model, column, len(x), len(y), np.median(x), np.median(y),
                             cliffs_delta(x, y), float(mannwhitneyu(x, y).pvalue)])  # fmt: skip
    columns = ["hypothesis", "model", "measure", "n_first", "n_second", "median_first",
               "median_second", "cliffs_delta", "p_value"]  # fmt: skip
    tests = pd.DataFrame(rows, columns=columns)
    tests["p_holm"] = holm(tests["p_value"].to_numpy())
    return tests


def is_pilot(strategy: str, pilot: dict[str, int]) -> bool:
    model, _, sample = strategy.split("/")
    return int(sample[1:]) < pilot.get(model, 0)


def _one_sample(name: str, measure: str, values: np.ndarray, reference: float, label: str) -> list:
    gap = values - reference
    p = float(wilcoxon(gap).pvalue) if (gap != 0).any() else 1.0
    return [name, label, measure, len(values), 1, np.median(values), reference,
            float(np.sign(gap).mean()), p]  # fmt: skip


def _two_samples(name: str, measure: str, x: np.ndarray, y: np.ndarray, label: str) -> list:
    return [name, label, measure, len(x), len(y), np.median(x), np.median(y),
            cliffs_delta(x, y), float(mannwhitneyu(x, y).pvalue)]  # fmt: skip


def confirmatory_tests(
    panel: pd.DataFrame, behaviour: pd.DataFrame, duels: pd.DataFrame, pilot: dict[str, int],
    noise: float = 0.05, larger: str = "qwen2.5-coder-14b", smaller: str = "qwen2.5-coder-7b",
) -> pd.DataFrame:  # fmt: skip
    """Second plan, fixed after the pilot and before the new sample was generated.

    Robustness is judged by levels at a fixed noise, not by a slope, on three levels: the
    payoff against the references, the payoff against one's own copy, and the probability
    that a GTFT mutant takes over. Pilot strategies are left out. The primary tests pool the
    models; the same tests per model are secondary, with their own Holm correction.
    """
    at = panel[panel["noise"] == noise].set_index("strategy")
    mutant = duels[(duels["noise"] == noise) & (duels["opponent"] == "GTFT")]
    table = (
        behaviour.set_index("strategy")[["model", "condition", "distance_to_tft"]]
        .join(at[["score", "self_score"]])
        .join(mutant.set_index("strategy")["invaded"])
    )
    table = table[[not is_pilot(s, pilot) for s in table.index]]
    reference = {"score": at.loc["GTFT", "score"], "self_score": at.loc["GTFT", "self_score"]}
    neutral = 1 / 20

    def block(group: pd.DataFrame, label: str) -> list:
        by = {c: g for c, g in group.groupby("condition")}
        rows = []
        if "P0" in by:
            p0 = by["P0"]
            rows.append(
                _one_sample(
                    "robustness: tournament, P0 against GTFT",
                    "score",
                    p0["score"].to_numpy(),
                    reference["score"],
                    label,
                )
            )
            rows.append(
                _one_sample(
                    "robustness: own copy, P0 against GTFT",
                    "self_score",
                    p0["self_score"].to_numpy(),
                    reference["self_score"],
                    label,
                )
            )
            rows.append(_one_sample("robustness: GTFT mutant, P0 against neutral", "invaded",
                                    p0["invaded"].to_numpy(), neutral, label))  # fmt: skip
            for name, condition, column in (
                ("noise announced: P3 against P0", "P3", "score"),
                ("noise announced: P3 against P0", "P3", "self_score"),
                ("memorisation: P4 against P0", "P4", "distance_to_tft"),
            ):
                if condition in by:
                    rows.append(_two_samples(name, column, by[condition][column].to_numpy(),
                                             p0[column].to_numpy(), label))  # fmt: skip
        return rows

    columns = ["hypothesis", "model", "measure", "n_first", "n_second", "median_first",
               "median_second", "cliffs_delta", "p_value"]  # fmt: skip
    primary = block(table, "all models")
    sizes = [table.loc[table["model"] == m, "score"].to_numpy() for m in (larger, smaller)]
    if all(len(s) for s in sizes):
        primary.append(_two_samples("size: 14B against 7B", "score", *sizes, "Qwen2.5-Coder"))
    secondary = [row for model, group in table.groupby("model") for row in block(group, model)]
    parts = []
    for rank, rows in (("primary", primary), ("secondary", secondary)):
        part = pd.DataFrame(rows, columns=columns)
        part.insert(0, "rank", rank)
        part["p_holm"] = holm(part["p_value"].to_numpy()) if len(part) else []
        parts.append(part)
    return pd.concat(parts, ignore_index=True)


def compare_levels(panel: pd.DataFrame, behaviour: pd.DataFrame, duels: pd.DataFrame) -> dict:
    """Do the three levels agree on the generated strategies? Not planned, added after the
    tests above were read. Expects the rows of one sample, references included."""
    mutant = duels[duels["opponent"] == "GTFT"][["strategy", "noise", "invaded"]]
    table = panel[panel["model"] != "classical"].merge(mutant, on=["strategy", "noise"])
    table = table.merge(behaviour[["strategy", "behaviour_id"]], on="strategy")
    gtft = panel[panel["strategy"] == "GTFT"].set_index("noise")
    measures = {"score": 1, "self_score": 1, "invaded": -1}  # sign: higher or lower is better
    out: dict = {}
    for noise, group in table.groupby("noise"):
        bar = {"score": gtft.loc[noise, "score"], "self_score": gtft.loc[noise, "self_score"],
               "invaded": 1 / 20}  # fmt: skip
        good = pd.DataFrame({m: sign * (group[m] - bar[m]) >= 0 for m, sign in measures.items()})
        ranks = group[list(measures)].corr("spearman")
        once = group[group["condition"] == "P0"].drop_duplicates("behaviour_id")
        out[f"{noise:g}"] = {
            "strategies": len(group),
            "at_least_gtft": good.sum().to_dict() | {"all": int(good.all(axis=1).sum())},
            "rank_correlation": {
                "score/self_score": ranks.loc["score", "self_score"],
                "score/invaded": ranks.loc["score", "invaded"],
                "self_score/invaded": ranks.loc["self_score", "invaded"],
            },
            "p0_worse": (~good[group["condition"] == "P0"]).mean().to_dict(),
            "p0_median": group.loc[group["condition"] == "P0", list(measures)].median().to_dict(),
            # Same tests with each distinct behaviour counted once.
            "p0_distinct": {
                "n": len(once),
                "median": once[list(measures)].median().to_dict(),
                "p_value": {m: _one_sample("", m, once[m].to_numpy(), bar[m], "")[-1]
                            for m in measures},
            },
        }  # fmt: skip
    return out


def median_strategies(panel: pd.DataFrame) -> pd.DataFrame:
    """The strategy of median payoff without noise, for each model and condition."""
    quiet = panel[(panel["noise"] == 0) & (panel["model"] != "classical")]
    rows = []
    for _, group in quiet.groupby(["model", "condition"]):
        ordered = group.sort_values(["score", "strategy"], ascending=[False, True])
        rows.append(ordered.iloc[(len(ordered) - 1) // 2])
    return pd.DataFrame(rows)[["model", "condition", "strategy", "score"]].reset_index(drop=True)
