"""Write results/SUMMARY.md and article/numbers.json from the latest complete runs.

The article reads its numbers from that file, so none of them is typed by hand.
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from scipy.stats import wilcoxon

from axllm.analysis import compare_groups
from axllm.balanced import (
    MEASURES,
    by_model,
    fixation_scale,
    fresh_sample,
    model_level,
    proximity,
    repeated_behaviours,
    single_strategies,
    unplanned,
    yields,
)
from axllm.config import BalancedConfig
from axllm.generate import is_usable
from axllm.llm_study import slopes
from axllm.plots import GRAPHS, RULES, decimal, short
from axllm.runinfo import latest_run

NUMBERS = Path("article/numbers.json")


SECOND_PLAN_END = 20  # later samples belong to the third plan


def read_metas(root: str | Path, max_index: int | None = SECOND_PLAN_END) -> pd.DataFrame:
    """Verdicts of the checks. ``status`` is the original one; ``usable`` adds the recheck."""
    rows = []
    for path in sorted(Path(root).glob("*/*/*/meta.json")):
        meta = json.loads(path.read_text(encoding="utf-8"))
        keep = ("model", "condition", "sample_id", "status", "reason", "attempts", "corrected")
        index = int(meta["sample_id"][1:])
        if max_index is not None and index >= max_index:
            continue
        extra = {"first_reason": meta["attempt_log"][0]["reason"], "index": index}
        rows.append({k: meta[k] for k in keep} | extra | {"usable": is_usable(meta)})
    return pd.DataFrame(rows)


HEADERS = {
    "graph": "Graph", "payoff": "Payoff", "rule": "Rule", "noise": "ε", "strategy": "Strategy",
    "nearest": "Nearest", "distance": "Distance", "distance_to_tft": "Distance to TFT",
    "nice": "Nice", "provocable": "Provocable", "forgiving": "Forgiving", "envy": "Envy",
    "start": "Invaders", "exact": "Exact", "ours": "axllm", "p_ours": "p (axllm)",
    "axelrod_runs": "axelrod runs", "p_axelrod": "p (axelrod)",
    "model": "Model", "condition": "Condition",
    "hypothesis": "Planned test", "measure": "Measure", "n_first": "n", "n_second": "n (other)",
    "median_first": "Median", "median_second": "Median (other)", "cliffs_delta": "Cliff's delta",
    "p_value": "p", "p_holm": "p (Holm)", "invader": "Invader", "error": "Error",
    "strategies": "Strategies", "valid": "Valid", "corrected": "Corrected",
    "rejected_first_attempt": "Rejected at first", "first_reason": "Reason", "count": "Count",
    "distinct": "Distinct", "stochastic": "Stochastic", "slope": "Slope",
    "distance_to_forgiving": "Distance to forgiving", "score_0": "Payoff, ε = 0",
    "self_score_0": "Own copy, ε = 0", "coop_0": "Cooperation, ε = 0",
    "score_0.05": "Payoff, ε = 0.05", "self_score_0.05": "Own copy, ε = 0.05",
    "coop_0.05": "Cooperation, ε = 0.05",
}  # fmt: skip
HEADERS |= {"question": "Question", "effect": "Effect", "share_worse": "Share worse than GTFT",
            "group": "Group", "median": "Median", "n": "n"}  # fmt: skip
VALUES = {True: "yes", False: "no"}


def markdown(table: pd.DataFrame) -> str:
    """Small table with readable headers."""
    table = table.rename(
        columns=lambda c: f"ε = {decimal(c)}" if isinstance(c, float) else HEADERS.get(c, c)
    )

    def cell(value: object) -> str:
        if isinstance(value, float):
            return "" if np.isnan(value) else decimal(value, 3)
        return VALUES.get(value, str(value)) if isinstance(value, bool | str) else str(value)

    lines = ["| " + " | ".join(map(str, table.columns)) + " |", "|" + "---|" * table.shape[1]]
    lines += ["| " + " | ".join(map(cell, row)) + " |" for row in table.itertuples(index=False)]
    return "\n".join(lines)


def interval(row: pd.Series, value: str, low: str, high: str, digits: int = 3) -> str:
    middle, lower, upper = (decimal(row[k], digits) for k in (value, low, high))
    return f"{middle} [{lower}, {upper}]"


def _controls(run: Path) -> tuple[str, dict]:
    data = json.loads((run / "controls.json").read_text(encoding="utf-8"))
    table = pd.DataFrame(data["cross_validation"])
    shares = data["nowak_may"]["shares"]
    text = [
        "Nowak and May, final share of cooperators by b: "
        + ", ".join(f"{b}: {decimal(s, 3)}" for b, s in shares.items())
        + f". Expected between 1.8 and 2: {decimal(data['nowak_may']['theory_1.8_to_2'], 3)}.",
        f"Neutral mutant: fixation {decimal(data['neutral']['fixation'], 4)}, expected 0.05 "
        f"(p = {decimal(data['neutral']['p_value'], 2)}).",
        f"Defector into Cooperator: {decimal(data['defector_into_cooperator']['simulated'], 3)} "
        f"simulated, {decimal(data['defector_into_cooperator']['exact'], 3)} exact.",
        markdown(table),
    ]
    return "\n\n".join(text), data


def _e1(run: Path) -> tuple[str, dict]:
    table = pd.read_csv(run / "ranking.csv")
    behaviour = pd.read_csv(run / "behaviour.csv")
    fixed = table[table["variant"] == "fixed"]
    other = table[table["variant"] == "prob_end"].set_index("strategy")
    view = pd.DataFrame(
        {
            "Rank": fixed["rank"].astype(int),
            "Strategy": fixed["strategy"],
            "Payoff [95% CI]": [
                interval(r, "score", "score_low", "score_high") for _, r in fixed.iterrows()
            ],
            "Cooperation": fixed["coop"],
            "Wins": fixed["win"],
            "Rank, random end": [int(other.loc[s, "rank"]) for s in fixed["strategy"]],
        }
    )
    rho = fixed.set_index("strategy")["rank"].corr(other["rank"], method="spearman")
    data = {
        "ranking": {r["strategy"]: {k: r[k] for k in ("rank", "score", "score_low", "score_high",
                                                       "coop", "win")}
                    for _, r in fixed.iterrows()},
        "spearman_prob_end": rho,
        "behaviour": behaviour.set_index("strategy").to_dict("index"),
    }  # fmt: skip
    text = markdown(view) + (
        f"\n\nSpearman correlation between the two rankings: {decimal(rho, 3)}."
        "\n\nMeasured behaviour:\n\n"
        + markdown(behaviour.drop(columns=["model", "condition"]))
        + _llm_comparisons(fixed, "score")
    )
    return text, data


def _llm_comparisons(table: pd.DataFrame, value: str) -> str:
    """Tests between models and conditions, one value per strategy. Empty without LLM data."""
    llm = table[table["model"] != "classical"]
    text = ""
    for group in ("model", "condition"):
        overall, pairs = compare_groups(llm, group, value)
        if len(pairs):
            text += (
                f"\n\nComparison by {group} "
                f"(Kruskal-Wallis p = {decimal(overall, 4)}):\n\n" + markdown(pairs)
            )
    return text


def _e2(run: Path) -> tuple[str, dict]:
    ecology = pd.read_csv(run / "ecology.csv")
    table = pd.read_csv(run / "ranking.csv")
    slopes = pd.read_csv(run / "slopes.csv")
    ranks = table.pivot(index="strategy", columns="noise", values="rank")
    ranks = ranks.sort_values(ranks.columns[0])
    view = ranks.astype(int).rename(columns=lambda e: f"ε = {decimal(e)}")
    view.insert(0, "Strategy", view.index)
    slope = slopes.set_index("strategy")
    view["Slope [95% CI]"] = [
        interval(slope.loc[s], "slope", "slope_low", "slope_high", 2) for s in view["Strategy"]
    ]
    data = {
        "rank": {f"{e:g}": ranks[e].to_dict() for e in ranks},
        "score": {
            f"{e:g}": g.set_index("strategy")["score"].to_dict() for e, g in table.groupby("noise")
        },
        "coop": {
            f"{e:g}": g.set_index("strategy")["coop"].to_dict() for e, g in table.groupby("noise")
        },
        "slope": slope[["slope", "slope_low", "slope_high"]].to_dict("index"),
    }
    text = "Rank by noise level, and slope of the payoff against ε:\n\n" + markdown(view)
    captions = {
        "self_score": "Payoff against its own copy",
        "beats_tft": "Share of random opponent weightings in which the strategy beats TFT",
        "first": "Share of weightings in which it ranks first",
    }
    for column, caption in captions.items():
        wide = ecology.pivot(index="strategy", columns="noise", values=column)
        data[column] = {f"{e:g}": wide[e].to_dict() for e in wide}
        text += f"\n\n{caption}:\n\n" + markdown(wide.reset_index())
    return text + _llm_comparisons(slopes, "slope"), data


def _e3(run: Path) -> tuple[str, dict]:
    table = pd.read_csv(run / "fixation.csv")
    n = yaml.safe_load((run / "config.yaml").read_text(encoding="utf-8"))["population"]
    counts = table.groupby(["noise", "selection"]).size().unstack(fill_value=0).reset_index()
    # Resistance of a resident: how few mutants are favoured against it.
    favoured = table[table["selection"] == "favoured"]
    invaded = favoured.groupby(["resident", "noise"]).size().unstack(fill_value=0)
    invaded = invaded.reindex(sorted(table["resident"].unique()), fill_value=0)
    view = invaded.rename(columns=lambda e: f"ε = {decimal(e)}")
    view.insert(0, "Resident", view.index)
    into_d = table[table["resident"] == "Defector"].pivot(
        index="mutant", columns="noise", values="fixation"
    )
    view_d = into_d.rename(columns=lambda e: f"ε = {decimal(e)}")
    view_d.insert(0, "Mutant", view_d.index)
    gap = (table["fixation"] - table["exact_mean_payoff"]).abs()
    key = table["mutant"] + ">" + table["resident"] + "/" + table["noise"].map("{:g}".format)
    data = {
        "fixation": dict(zip(key, table["fixation"], strict=True)),
        "pairs": len(table),
        "population": n,
        "invaders_favoured": {f"{e:g}": invaded[e].to_dict() for e in invaded},
        "into_defector": {f"{e:g}": into_d[e].to_dict() for e in into_d},
        "counts": {f"{r['noise']:g}": r.drop("noise").to_dict() for _, r in counts.iterrows()},
        "mean_gap_to_formula": gap.mean(),
        "max_gap_to_formula": gap.max(),
    }
    text = (
        f"{len(table)} mutant-resident pairs. Mean absolute gap to the formula applied to "
        f"mean payoffs: {decimal(gap.mean(), 4)} (maximum {decimal(gap.max(), 3)}).\n\n"
        "Number of favoured mutants (fixation above 1/N, p < 0.05 after Holm) against each "
        "resident:\n\n" + markdown(view) + "\n\nFixation of a mutant in a population of "
        "Defector (neutral value 0.05):\n\n" + markdown(view_d)
    )
    return text, data


def _e4(run: Path) -> tuple[str, dict]:
    invasions, mixes = pd.read_csv(run / "invasions.csv"), pd.read_csv(run / "mixes.csv")
    name = {**GRAPHS, **RULES}
    data: dict = {"invasion": {}, "mix": {}}
    for _, r in invasions.iterrows():
        key = "/".join([f"{r['noise']:g}", r["graph"], r["rule"], r["payoff"], r["invader"],
                        r["resident"]])  # fmt: skip
        data["invasion"][key] = {k: r[k] for k in ("share", "low", "high", "extinct", "takeover")}
    for _, r in mixes.iterrows():
        key = "/".join([f"{r['noise']:g}", r["graph"], r["rule"], r["payoff"], r["strategy"]])
        data["mix"][key] = {k: r[k] for k in ("share", "low", "high", "cooperation")}
    series = pd.read_parquet(run / "trajectories.parquet")
    series = series[series["payoff"] == "mean"]
    peaks = series.loc[series.groupby(["noise", "graph", "rule", "strategy"])["share"].idxmax()]
    data["peak"] = {
        "/".join([f"{r['noise']:g}", r["graph"], r["rule"], r["strategy"]]): {
            "share": r["share"], "generation": r["generation"],
        }
        for _, r in peaks.iterrows()
    }  # fmt: skip
    coop = mixes.drop_duplicates(["noise", "graph", "rule", "payoff"])
    coop = coop.pivot_table(index=["graph", "payoff", "rule"], columns="noise",
                            values="cooperation").reset_index()  # fmt: skip
    coop["graph"], coop["rule"] = coop["graph"].map(name), coop["rule"].map(name)
    coop = coop.rename(columns={"graph": "Graph", "payoff": "Payoff", "rule": "Rule"})
    into = invasions[invasions["resident"] == "Defector"]
    wide = into.pivot_table(index=["graph", "payoff", "rule", "noise"], columns="invader",
                            values="share").reset_index()  # fmt: skip
    wide["graph"], wide["rule"] = wide["graph"].map(name), wide["rule"].map(name)
    wide = wide.rename(columns=lambda c: short(str(c)))
    back = invasions[invasions["invader"] == "Defector"]
    wide_back = back.pivot_table(index=["graph", "payoff", "rule", "noise"], columns="resident",
                                 values="share").reset_index()  # fmt: skip
    wide_back["graph"] = wide_back["graph"].map(name)
    wide_back["rule"] = wide_back["rule"].map(name)
    wide_back = wide_back.rename(columns=lambda c: short(str(c)))
    text = (
        "Final cooperation in mixed populations, by ε:\n\n"
        + markdown(coop)
        + "\n\nFinal share of invaders starting from 25 nodes out of 900, residents Defector:\n\n"
        + markdown(wide)
        + "\n\nFinal share of Defector starting from 25 nodes, by resident:\n\n"
        + markdown(wide_back)
    )
    return text, data


def _generation(root: str) -> str:
    metas = read_metas(root)
    if metas.empty:
        return (
            "**No strategy has been generated by a language model yet.** Every result below "
            "concerns the classical reference strategies and says nothing about language models."
        )
    groups = metas.groupby(["model", "condition"])
    table = groups.agg(
        strategies=("status", "size"),
        valid=("status", lambda s: int((s == "valid").sum())),
        corrected=("corrected", "sum"),
        rejected_first_attempt=("first_reason", lambda s: float((s != "").mean())),
    ).reset_index()
    reasons = metas.loc[metas["first_reason"] != "", "first_reason"].value_counts().reset_index()
    return (
        markdown(table) + "\n\nReasons for rejection at the first attempt:\n\n" + markdown(reasons)
    )


def _llm(run: Path) -> tuple[str, dict]:
    """The pilot keeps its own section and numbers; the second sample adds its own."""
    from axllm.llm_study import compare_levels, is_pilot

    files = ("panel", "behaviour", "duels", "invasions", "tests", "medians", "failures")
    read = {name: pd.read_csv(run / f"{name}.csv") for name in files}
    optional = run / "confirmatory.csv"
    confirmatory = pd.read_csv(optional) if optional.exists() else pd.DataFrame()
    config = yaml.safe_load((run / "config.yaml").read_text(encoding="utf-8"))
    pilot = config.get("pilot") or {}
    if not pilot:
        return _llm_sample(read)

    def part(keep_pilot: bool) -> dict:
        out = {}
        for name, table in read.items():
            if "strategy" in table and name != "medians":
                ids = table["strategy"]
                generated = ids.str.count("/") == 2
                mask = ~generated | (ids.where(generated, "a/P0/s00").map(
                    lambda s: is_pilot(s, pilot)) == keep_pilot)  # fmt: skip
                table = table[mask].reset_index(drop=True)
            out[name] = table
        return out

    text, data = _llm_sample(part(True))
    second = part(False)
    main_text, main = _llm_sample(second, main=True)
    main["compare_levels"] = compare_levels(second["panel"], second["behaviour"], second["duels"])
    metas = read_metas(config["llm_root"])
    ids = metas["model"] + "/" + metas["condition"] + "/" + metas["sample_id"]
    metas = metas[[not is_pilot(i, pilot) for i in ids]]
    valid = metas.assign(valid=metas["status"] == "valid").groupby("model")["valid"]
    main["generation"] = {
        "answers": len(metas),
        "valid": int((metas["status"] == "valid").sum()),
        "by_model": valid.agg(["size", "sum"]).rename(columns={"size": "answers", "sum": "valid"})
        .to_dict("index"),
        "final_reasons": metas.loc[metas["status"] != "valid", "reason"].value_counts().to_dict(),
    }  # fmt: skip
    main["confirmatory"] = confirmatory.to_dict("records")
    data["main"] = main
    text = (
        "### Pilot (first ten samples of the first two models)\n\n"
        + text
        + "\n\n### Second sample\n\n"
        + "Tests fixed in NOTES.md before generation, pilot left out, Holm within each rank:\n\n"
        + markdown(confirmatory)
        + "\n\nHow many strategies do at least as well as GTFT, and whether the three levels rank "
        "them alike (Spearman). Not planned:\n\n"
        + markdown(_levels_table(main["compare_levels"]))
        + "\n\n"
        + main_text
    )
    return text, data


def _levels_table(levels: dict) -> pd.DataFrame:
    rows = []
    for noise, at in levels.items():
        good, rho = at["at_least_gtft"], at["rank_correlation"]
        rows.append({
            "ε": noise, "Strategies": at["strategies"], "Tournament": good["score"],
            "Own copy": good["self_score"], "GTFT mutant": good["invaded"],
            "All three": good["all"],
            "ρ tournament, own copy": rho["score/self_score"],
            "ρ tournament, taken over": rho["score/invaded"],
            "ρ own copy, taken over": rho["self_score/invaded"],
        })  # fmt: skip
    return pd.DataFrame(rows)


def _llm_sample(read: dict[str, pd.DataFrame], main: bool = False) -> tuple[str, dict]:
    panel, behaviour = read["panel"], read["behaviour"]
    keys = ["model", "condition"]
    slope = slopes(panel)
    llm = panel[panel["model"] != "classical"]
    groups = behaviour.groupby(keys)
    table = pd.DataFrame(
        {
            "strategies": groups.size(),
            "distinct": groups["behaviour_id"].nunique(),
            "stochastic": groups["stochastic"].mean(),
            "nice": groups["nice"].mean(),
            "slope": slope[slope["model"] != "classical"].groupby(keys)["slope"].median(),
            "distance_to_tft": groups["distance_to_tft"].median(),
            "distance_to_forgiving": groups["distance_to_forgiving"].median(),
        }
    )
    for noise in (0.0, 0.05):
        at = llm[llm["noise"] == noise].groupby(keys)[["score", "self_score", "coop"]].median()
        table = table.join(at.add_suffix(f"_{noise:g}"))
    mutant = read["duels"]
    mutant = mutant[(mutant["noise"] == 0.05) & (mutant["opponent"] == "GTFT")]
    table = table.join(mutant.groupby(keys)["invaded"].median().rename("gtft_invades_0.05"))
    nearest = behaviour.groupby([*keys, "nearest"]).size().unstack(fill_value=0)
    duels = read["duels"].groupby([*keys, "opponent", "noise"])[["invades", "invaded"]].median()
    invasions = read["invasions"]
    held = invasions.assign(majority=invasions["share"] > 0.5)
    held = held.groupby([*keys, "noise", "graph", "rule"])["majority"].mean().reset_index()
    middle = invasions[invasions["strategy"].isin(read["medians"]["strategy"])]
    middle = middle[middle["condition"] == "P0"]
    wide = middle.pivot_table(index=["model", "noise", "rule"], columns="graph", values="share")
    references = panel[panel["model"] == "classical"].set_index("strategy")
    quiet = panel[panel["noise"] == 0].merge(slope[["strategy", "slope"]], on="strategy")
    score = quiet.set_index("strategy")["score"]
    mine = quiet[quiet["model"] != "classical"]
    copies = behaviour[behaviour["distance_to_tft"] == 0]
    middle_p0 = panel[panel["strategy"].isin(middle["strategy"]) & (panel["noise"] == 0)]
    data = {
        "groups": {"/".join(k): r.to_dict() for k, r in table.iterrows()},
        "nearest": {"/".join(k): r[r > 0].to_dict() for k, r in nearest.iterrows()},
        "tests": read["tests"].to_dict("records"),
        "medians": read["medians"].to_dict("records"),
        "duels": {"/".join(map(str, k)): r.to_dict() for k, r in duels.iterrows()},
        "majority": {
            f"{r.model}/{r.condition}/{r.noise:g}/{r.graph}/{r.rule}": r.majority
            for r in held.itertuples()
        },
        "median_invasion": {
            f"{r.model}/{r.noise:g}/{r.graph}/{r.rule}": r.share for r in middle.itertuples()
        },
        "reference_slope": slope[slope["model"] == "classical"]
        .set_index("strategy")["slope"].to_dict(),
        "reference_score": {
            f"{e:g}": g["score"].to_dict() for e, g in references.groupby("noise")
        },
        "strategies": len(behaviour),
        "tft_copies": len(copies),
        "tft_copies_disguised": int((copies["condition"] == "P4").sum()),
        "disguised": int((behaviour["condition"] == "P4").sum()),
        "best_score": mine["score"].max(),
        "below_random": int((mine["score"] < score.get("Random", 0)).sum()),
        "slope_score_correlation": mine[["slope", "score"]].corr("spearman").iloc[0, 1],
        "median_self_score": middle_p0.set_index("model")["self_score"].to_dict(),
        "nearest_overall": behaviour["nearest"].value_counts().to_dict(),
        "failures": read["failures"].to_dict("records"),
        "distinct": int(behaviour["behaviour_id"].nunique()),
    }  # fmt: skip
    p0 = behaviour[behaviour["condition"] == "P0"]["strategy"]
    data["levels"] = {
        f"{r.model}/{r.condition}": {
            "score": r.score, "self_score": r.self_score, "invaded": r.invaded,
        }
        for r in panel[panel["noise"] == 0.05]
        .merge(read["duels"].query("noise == 0.05 and opponent == 'GTFT'")[["strategy", "invaded"]],
               on="strategy")
        .groupby(keys)[["score", "self_score", "invaded"]].median().reset_index().itertuples()
    }  # fmt: skip
    data["p0_majority"] = {
        f"{m}/{e:g}/{g}/{r}": v
        for (m, e, g, r), v in invasions[invasions["strategy"].isin(p0)]
        .assign(majority=lambda t: t["share"] > 0.5)
        .groupby(["model", "noise", "graph", "rule"])["majority"].mean().items()
    }  # fmt: skip
    data["models"] = sorted(behaviour["model"].unique())
    text = (
        "Medians by group, except counts and the shares of stochastic and nice strategies:\n\n"
        + markdown(table.reset_index())
    )
    if main:
        return text, data
    text += (
        "\n\nPlanned tests, Holm correction over all rows:\n\n"
        + markdown(read["tests"])
        + "\n\nValidated programs that crashed during the study, left out of every table:\n\n"
        + markdown(read["failures"])
        + "\n\nNearest reference strategy:\n\n"
        + markdown(nearest.reset_index())
        + "\n\nFinal share of the P0 strategy of median payoff, invading Defector:\n\n"
        + markdown(wide.reset_index())
    )
    return text, data


def _balanced(run: Path) -> tuple[str, dict]:
    """Third plan: rate of usable programs, seven planned tests, secondary results."""
    config = yaml.safe_load((run / "config.yaml").read_text(encoding="utf-8"))
    files = ("tests", "sensitivity", "failures", "strategies")
    tests, sensitivity, failures, strategies = (pd.read_csv(run / f"{f}.csv") for f in files)
    metas = read_metas(config["llm_root"], max_index=None)
    metas = metas[metas["index"] >= metas["model"].map(config["pilot"]).fillna(0)]
    metas["new"] = metas["index"] >= config["first_index"]
    metas["accepted_before"] = metas["status"] == "valid"
    second, new = metas[~metas["new"]], metas[metas["new"]]
    rates = pd.DataFrame({
        "answers": second.groupby("model").size(),
        "before": second.groupby("model")["accepted_before"].sum(),
        "after": second.groupby("model")["usable"].sum(),
        "new_answers": new.groupby("model").size(),
        "new_usable": new.groupby("model")["usable"].sum(),
    }).fillna(0).astype(int)  # fmt: skip
    cells = metas.groupby(["model", "condition"])["usable"].agg(["size", "sum"]).reset_index()
    first = strategies["model"].map(config["pilot"]).fillna(0)
    equal = strategies[strategies["index"] >= first].groupby(["model", "condition"])
    sizes = equal.size().clip(upper=config["group_size"])
    medians = equal.head(config["group_size"]).groupby(["model", "condition"])[
        ["score", "self_score", "invaded", "distance_to_tft"]
    ].median()  # fmt: skip
    reference = tests.drop_duplicates("measure").set_index("measure")["median_second"]
    plan = BalancedConfig(**config)
    checks = unplanned(strategies, reference, plan)
    behaviour = pd.read_csv(run / "behaviour.csv")[["strategy", "nearest", "distance"]]
    described = strategies.merge(behaviour, on="strategy")
    repeats, nearest = repeated_behaviours(described, plan), proximity(described, plan)
    models = by_model(described, reference, plan)
    levels, output = model_level(strategies, reference, plan), yields(strategies, reference)
    level_rows = [
        {"model": m, "measure": k, "distinct": v["distinct"], **v[k]}
        for m, v in levels.items() for k in MEASURES
    ]  # fmt: skip
    singles = single_strategies(strategies, plan)
    data = {
        "unplanned": checks,
        "repeats": repeats,
        "by_model": models,
        "model_level": levels,
        "yields": output,
        "scale": fixation_scale(float(tests["median_first"][2])),
        "single": singles,
        "proximity": nearest,
        "tests": tests.astype(object).where(tests.notna(), None).to_dict("records"),
        "sensitivity": sensitivity.to_dict("records"),
        "rates": rates.to_dict("index"),
        "totals": {k: int(v) for k, v in rates.sum().items()},
        "lowest_cells": cells.assign(rate=cells["sum"] / cells["size"])
        .nsmallest(3, "rate").to_dict("records"),
        "group_sizes": {"smallest": int(sizes.min()), "largest": int(sizes.max()),
                        "groups": len(sizes)},
        "crashed_later": len(failures),
        "last_index": int(metas["index"].max()),
    }  # fmt: skip
    usable = rates.rename(columns={
        "answers": "Answers", "before": "Usable, first checks", "after": "Usable, corrected",
        "new_answers": "New answers", "new_usable": "Usable, new",
    })  # fmt: skip
    text = "\n\n".join([
        "Third plan of NOTES.md, 5% noise. Usable programs by model, pilot left out:",
        markdown(usable.reset_index()),
        "By condition, corrected checks, all answers:",
        markdown(cells.rename(columns={"size": "Answers", "sum": "Usable"})),
        "First 100 answers of each model, corrected checks: programs that run (95% Wilson "
        "interval), then programs that do at least as well as GTFT:",
        markdown(pd.DataFrame(output).T.reset_index()),
        "Each model on its own, new P0 strategies, each behaviour once: median, 95% bootstrap "
        "interval, gap to GTFT or to the neutral value:",
        markdown(pd.DataFrame(level_rows)),
        f"Of {singles['behaviours']} behaviours, {singles['weaker']} yield to the GTFT mutant more "
        f"often than 1/20 and {singles['stronger']} less often (binomial tests, Holm).",
        "Planned tests, Holm correction over the seven rows:",
        markdown(tests),
        "Secondary results:",
        markdown(sensitivity),
        "Checks added after the planned tests were read. Size, 14B against 7B, stratified by "
        "condition:",
        markdown(pd.DataFrame(checks["size"]).T.reset_index()),
        "Cliff's delta on the tournament payoff in each condition:",
        markdown(pd.DataFrame([checks["size_by_condition"]])),
        "Strategies of the equal groups that do at least as well as GTFT:",
        markdown(pd.DataFrame([checks["at_least_gtft"]])),
        f"New P0 strategies: {repeats['programs']} programs, {repeats['distinct']} distinct "
        f"behaviours, {repeats['unique']} of them written once. Largest groups:",
        markdown(pd.DataFrame(repeats["groups"])),
        "GTFT mutant, mean of each behaviour instead of its first program: median "
        f"{repeats['mutant_group_mean']['median']:.3f}, "
        f"p = {repeats['mutant_group_mean']['p_value']:.4f}.",
        "Test on the GTFT mutant with one model left out, uncorrected p:",
        markdown(pd.Series(models["mutant_p_without"], name="p").rename_axis("without")
                 .reset_index()),
        "Medians of the new P0 strategies, 95% interval when models are resampled:",
        markdown(pd.DataFrame(models["median_interval"], index=["low", "high"]).T.reset_index()),
        "Nearest reference strategy, by moves played, equal groups:",
        markdown(pd.Series(nearest["nearest"], name="programs").rename_axis("reference")
                 .reset_index()),
        "Medians of the equal groups (group sizes "
        f"{data['group_sizes']['smallest']} to {data['group_sizes']['largest']}):",
        markdown(medians.reset_index()),
        "Programs that crashed during the study:",
        markdown(failures),
    ])  # fmt: skip
    return text, data


def _probes(run: Path) -> tuple[str, dict]:
    """Do behaviours defined without noise hold in new matches?"""
    groups, pairs, crashes = (pd.read_csv(run / f"{f}.csv") for f in ("groups", "pairs", "crashes"))
    balanced = latest_run("balanced", run.parent.parent)
    plan = BalancedConfig(
        **yaml.safe_load((balanced / "config.yaml").read_text(encoding="utf-8"))
    )  # fmt: skip
    fresh = fresh_sample(pd.read_csv(balanced / "strategies.csv"), plan).merge(
        groups, on="strategy"
    )
    pairs = pairs[pairs["first"].isin(fresh["strategy"]) & pairs["second"].isin(fresh["strategy"])]
    kinds = {"quiet": pairs[pairs["noise"] == 0], "noisy": pairs[pairs["noise"] > 0]}
    data: dict = {
        "programs": len(fresh),
        "pairs": len(kinds["quiet"]),
        "matches": {k: int(v["matches"].iloc[0]) for k, v in kinds.items()},
        "different": {
            k: float(v["different"].sum() / v["matches"].sum()) for k, v in kinds.items()
        },
        "groups_that_split": int((fresh.groupby("original")["all"].nunique() > 1).sum()),
        "crashes": len(crashes),
        "behaviours": {},
    }  # fmt: skip
    for name in ("original", "quiet", "all"):
        once = fresh.drop_duplicates(name)["invaded"]
        data["behaviours"][name] = {
            "count": len(once), "median": float(once.median()),
            "p_value": float(wilcoxon(once - 1 / 20).pvalue),
            "models": {m: float(g.drop_duplicates(name)["invaded"].median())
                       for m, g in fresh.groupby("model")},
        }  # fmt: skip
    table = pd.DataFrame(data["behaviours"]).T.drop(columns="models").reset_index()
    return (
        f"{data['pairs']} pairs of new P0 programs share a behaviour. In a new match they differ "
        f"with frequency {data['different']['quiet']:.4f} without noise and "
        f"{data['different']['noisy']:.3f} at 5% noise. Behaviours when the old probes are used, "
        "then the new ones without noise, then all; median takeover by GTFT and Wilcoxon p:\n\n"
        + markdown(table)
    ), data


def _long(run: Path) -> tuple[str, dict]:
    """Network runs of 5000 generations."""
    classical, generated = pd.read_csv(run / "classical.csv"), pd.read_csv(run / "generated.csv")
    mix = classical[classical["scenario"] == "mix"]
    strong = mix[mix["rule"].isin(["fermi_1", "fermi_10"]) & (mix["noise"] > 0)]
    once = strong.drop_duplicates(["noise", "graph", "rule"])
    invasion = classical[
        (classical["scenario"] == "invasion") & (classical["strategy"] == classical["invader"])
    ]
    moved = invasion[(invasion["share_5000"] - invasion["share_500"]).abs() > 0.1]
    steps = (500, 2500, 5000)
    data = {
        "settled": {g: float(once[f"settled_{g}"].mean()) for g in steps},
        "least_settled": float(once["settled_5000"].min()),
        "mix": {
            f"{r.noise:g}/{r.graph}/{r.rule}/{r.strategy}": {
                g: getattr(r, f"share_{g}") for g in steps
            }
            for r in strong.itertuples()
        },
        "cooperation": {
            f"{r.noise:g}/{r.graph}/{r.rule}": {g: getattr(r, f"cooperation_{g}") for g in steps}
            for r in once.itertuples()
        },
        "invasions": {
            rule: {"moved": int((moved["rule"] == rule).sum()), "of": len(part)}
            for rule, part in invasion.groupby("rule")
        },
        "generated": {
            graph: {g: float((part[f"share_{g}"] > 0.5).mean()) for g in steps}
            | {"settled_500": float(part["settled_500"].mean()), "programs": len(part)}
            for graph, part in generated.groupby("graph")
        },
    }
    columns = ["noise", "graph", "rule", "strategy", *[f"share_{g}" for g in steps]]
    settled = ["noise", "graph", "rule", *[f"settled_{g}" for g in steps],
               *[f"cooperation_{g}" for g in steps]]  # fmt: skip
    return "\n\n".join([
        "Mixed populations under the Fermi rule, share of runs settled and cooperation:",
        markdown(mix.drop_duplicates(["noise", "graph", "rule"])[settled]),
        "Shares with noise and β of 1 or 10:",
        markdown(strong[columns]),
        "Invasions whose final share moves by more than 0.1 after 500 generations:",
        markdown(moved[["noise", "graph", "rule", "invader", "resident",
                        *[f"share_{g}" for g in steps]]]),
        "Share of P0 programs that hold more than half of a Defector population:",
        markdown(pd.DataFrame(data["generated"]).T.reset_index()),
    ]), data  # fmt: skip


SECTIONS = {
    "controls": ("Controls", _controls),
    "e1": ("E1: tournament without noise", _e1),
    "e2": ("E2: effect of noise", _e2),
    "e3": ("E3: Moran process", _e3),
    "e4": ("E4: networks", _e4),
    "llm": ("Generated strategies", _llm),
    "balanced": ("Generated strategies: equal groups and replication", _balanced),
    "probes": ("Follow-up: more probes", _probes),
    "long": ("Follow-up: longer network runs", _long),
}


def write_summary(results: Path) -> Path:
    runs = {name: latest_run(name, results) for name in SECTIONS}
    llm_root = "strategies/llm"
    if runs["llm"]:
        config = yaml.safe_load((runs["llm"] / "config.yaml").read_text(encoding="utf-8"))
        llm_root = config["llm_root"]
    parts = [
        "# Results",
        "Written by `python -m axllm figures`. Do not edit by hand. Intervals are 95% bootstrap "
        "intervals unless stated otherwise.",
        "## Generation",
        _generation(llm_root),
    ]
    numbers = {}
    for name, (title, function) in SECTIONS.items():
        if runs[name]:
            text, numbers[name] = function(runs[name])
            parts += [f"## {title}", f"Source: `{runs[name].as_posix()}`", text]
    path = results / "SUMMARY.md"
    path.write_text("\n\n".join(parts) + "\n", encoding="utf-8", newline="\n")
    if results == Path("results"):  # the article only reads real results
        text = json.dumps(numbers, indent=1, ensure_ascii=False, default=float)
        NUMBERS.write_text(text + "\n", encoding="utf-8", newline="\n")
    return path
