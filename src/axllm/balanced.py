"""Third analysis plan: groups of equal size, and a replication on new answers.

The plan is in NOTES.md and was fixed before the new answers were generated. It only uses the
payoff against the references, the payoff against a copy and the fixation of a GTFT mutant.
"""

import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.stats import binomtest, wilcoxon

from axllm.analysis import cliffs_delta, holm
from axllm.config import BalancedConfig

NOISE = 0.05
PERMUTATIONS = 20_000


def strategy_table(
    panel: pd.DataFrame, behaviour: pd.DataFrame, duels: pd.DataFrame
) -> tuple[pd.DataFrame, pd.Series]:
    """One row per generated strategy at 5% noise, and the GTFT values."""
    at = panel[panel["noise"] == NOISE]
    mutant = duels[(duels["noise"] == NOISE) & (duels["opponent"] == "GTFT")]
    table = at[at["model"] != "classical"].merge(mutant[["strategy", "invaded"]], on="strategy")
    table = table.merge(behaviour[["strategy", "behaviour_id", "distance_to_tft"]], on="strategy")
    table["index"] = table["strategy"].str.extract(r"/s(\d+)$", expand=False).astype(int)
    bar = at[at["strategy"] == "GTFT"].iloc[0][["score", "self_score"]].astype(float)
    bar["invaded"] = 1 / 20
    return table.sort_values(["model", "condition", "index"]).reset_index(drop=True), bar


def fresh_sample(table: pd.DataFrame, config: BalancedConfig) -> pd.DataFrame:
    """The first usable P0 strategies of each model written after the plan."""
    new = table[(table["condition"] == "P0") & (table["index"] >= config.first_index)]
    return new.groupby("model").head(config.fresh_size)


def balanced_sample(table: pd.DataFrame, config: BalancedConfig) -> pd.DataFrame:
    """The first usable strategies of each group, pilot left out."""
    first = table["model"].map(lambda m: config.pilot.get(m, 0))
    return table[table["index"] >= first].groupby(["model", "condition"]).head(config.group_size)


def stratified_test(x: pd.DataFrame, y: pd.DataFrame, value: str, stratum: str) -> tuple:
    """Mean over strata of Cliff's delta, and its two-sided permutation p-value.

    Labels are exchanged inside a stratum only, so each stratum has the same weight and a
    difference between strata cannot pass for an effect.
    """
    rng = np.random.default_rng(0)
    observed, null = [], np.zeros(PERMUTATIONS)
    for name in sorted(set(x[stratum]) & set(y[stratum])):
        a = x.loc[x[stratum] == name, value].to_numpy()
        b = y.loc[y[stratum] == name, value].to_numpy()
        observed.append(cliffs_delta(a, b))
        both = np.concatenate([a, b])
        signs = np.sign(np.subtract.outer(both, both))
        for k in range(PERMUTATIONS):
            order = rng.permutation(len(both))
            null[k] += signs[np.ix_(order[: len(a)], order[len(a) :])].mean()
    null /= len(observed)
    effect = float(np.mean(observed))
    extreme = np.sum(np.abs(null) >= abs(effect) - 1e-12)
    return effect, float((extreme + 1) / (PERMUTATIONS + 1)), len(observed)


def primary_tests(table: pd.DataFrame, bar: pd.Series, config: BalancedConfig) -> pd.DataFrame:
    """The seven questions of the second plan, with the sampling corrected."""
    once = fresh_sample(table, config).drop_duplicates("behaviour_id")
    rows = []
    for question, measure, worse in (
        ("tournament, new P0 against GTFT", "score", -1),
        ("own copy, new P0 against GTFT", "self_score", -1),
        ("GTFT mutant, new P0 against neutral", "invaded", 1),
    ):
        gap = once[measure].to_numpy() - bar[measure]
        p = float(wilcoxon(gap).pvalue) if (gap != 0).any() else 1.0
        rows.append([question, measure, len(once), 0, once[measure].median(), bar[measure],
                     float(np.sign(gap).mean()), p, float((worse * gap > 0).mean())])  # fmt: skip
    equal = balanced_sample(table, config)
    by = {c: equal[equal["condition"] == c] for c in ("P0", "P3", "P4")}
    size = {m: equal[equal["model"] == m] for m in config.sizes}
    for question, measure, x, y, stratum in (
        ("noise announced: P3 against P0", "score", by["P3"], by["P0"], "model"),
        ("noise announced: P3 against P0", "self_score", by["P3"], by["P0"], "model"),
        ("memorisation: P4 against P0", "distance_to_tft", by["P4"], by["P0"], "model"),
        ("size: 14B against 7B", "score", size[config.sizes[0]], size[config.sizes[1]],
         "condition"),
    ):  # fmt: skip
        if not (set(x[stratum]) & set(y[stratum])):
            continue
        effect, p, _ = stratified_test(x, y, measure, stratum)
        rows.append([question, measure, len(x), len(y), x[measure].median(), y[measure].median(),
                     effect, p, np.nan])  # fmt: skip
    columns = ["question", "measure", "n_first", "n_second", "median_first", "median_second",
               "effect", "p_value", "share_worse"]  # fmt: skip
    tests = pd.DataFrame(rows, columns=columns)
    tests["p_holm"] = holm(tests["p_value"].to_numpy())
    return tests


def sensitivity(table: pd.DataFrame, bar: pd.Series, config: BalancedConfig) -> pd.DataFrame:
    """Secondary: the first three tests by model, and every new P0 strategy counted."""
    fresh = fresh_sample(table, config)
    groups = {"all models, every strategy": fresh}
    groups |= {
        f"{m}, distinct": g.drop_duplicates("behaviour_id") for m, g in fresh.groupby("model")
    }
    rows = []
    for name, group in groups.items():
        for measure, worse in (("score", -1), ("self_score", -1), ("invaded", 1)):
            gap = group[measure].to_numpy() - bar[measure]
            p = float(wilcoxon(gap).pvalue) if (gap != 0).any() else 1.0
            rows.append([name, measure, len(group), group[measure].median(),
                         float((worse * gap > 0).mean()), p])  # fmt: skip
    columns = ["group", "measure", "n", "median", "share_worse", "p_value"]
    out = pd.DataFrame(rows, columns=columns)
    by_model = out["group"] != "all models, every strategy"
    out["p_holm"] = out["p_value"]
    out.loc[by_model, "p_holm"] = holm(out.loc[by_model, "p_value"].to_numpy())
    return out


def unplanned(table: pd.DataFrame, bar: pd.Series, config: BalancedConfig) -> dict:
    """Checks added after the planned tests were read. They describe, they confirm nothing."""
    equal = balanced_sample(table, config)
    large, small = (equal[equal["model"] == m] for m in config.sizes)
    once = [g.drop_duplicates(["condition", "behaviour_id"]) for g in (large, small)]
    size = {}
    for name, (x, y), measure in (
        ("score_distinct", once, "score"),
        ("self_score", (large, small), "self_score"),
        ("invaded", (large, small), "invaded"),
    ):
        effect, p, _ = stratified_test(x, y, measure, "condition")
        size[name] = {"effect": effect, "p_value": p, "n_first": len(x), "n_second": len(y)}
    by_condition = {
        c: cliffs_delta(
            g["score"].to_numpy(), small.loc[small["condition"] == c, "score"].to_numpy()
        )
        for c, g in large.groupby("condition")
    }
    passes = pd.DataFrame({
        "score": equal["score"] >= bar["score"],
        "self_score": equal["self_score"] >= bar["self_score"],
        "invaded": equal["invaded"] <= bar["invaded"],
    })  # fmt: skip
    at_least = {k: int(v) for k, v in passes.sum().items()}
    at_least |= {"all": int(passes.all(axis=1).sum()), "strategies": len(equal)}
    return {"size": size, "size_by_condition": by_condition, "at_least_gtft": at_least}


def repeated_behaviours(table: pd.DataFrame, config: BalancedConfig) -> dict:
    """How often the new P0 strategies repeat one another, and what counting them once changes.

    Two programs share a behaviour when they play the same moves against the probes, without
    noise. ``groups`` shows how far such programs still differ once there is noise.
    """
    fresh = fresh_sample(table, config)
    sizes = fresh["behaviour_id"].value_counts()
    groups = []
    for behaviour in sizes.index[:3]:
        group = fresh[fresh["behaviour_id"] == behaviour]
        row = {"nearest": group["nearest"].iloc[0], "distance": group["distance"].iloc[0],
               "programs": len(group), "models": group["model"].nunique()}  # fmt: skip
        for measure in ("self_score", "invaded"):
            row[f"{measure}_min"], row[f"{measure}_max"] = group[measure].agg(["min", "max"])
        groups.append(row)
    mean = fresh.groupby("behaviour_id")["invaded"].mean()
    return {
        "programs": len(fresh),
        "distinct": len(sizes),
        "unique": int((sizes == 1).sum()),
        "in_several_models": int((fresh.groupby("behaviour_id")["model"].nunique() > 1).sum()),
        "groups": groups,
        "mutant_group_mean": {
            "median": float(mean.median()),
            "p_value": float(wilcoxon(mean - 1 / 20).pvalue),
        },
    }


def by_model(table: pd.DataFrame, bar: pd.Series, config: BalancedConfig) -> dict:
    """How much the pooled result on new P0 strategies depends on the six models drawn.

    The interval resamples models, then behaviours inside each model. Six models are few for
    such a bootstrap, so the interval is probably too narrow.
    """
    fresh = fresh_sample(table, config)
    once = fresh.drop_duplicates("behaviour_id")
    without = {}
    for model in sorted(fresh["model"].unique()):
        gap = once.loc[once["model"] != model, "invaded"] - bar["invaded"]
        without[model] = float(wilcoxon(gap).pvalue)
    rng = np.random.default_rng(0)
    own = fresh.drop_duplicates(["model", "behaviour_id"])
    groups = [g for _, g in own.groupby("model")]
    intervals = {}
    for measure in ("score", "self_score", "invaded"):
        values = [g[measure].to_numpy() for g in groups]
        medians = []
        for _ in range(5_000):
            drawn = [values[k] for k in rng.integers(0, len(values), len(values))]
            medians.append(np.median(np.concatenate([rng.choice(v, len(v)) for v in drawn])))
        intervals[measure] = np.percentile(medians, [2.5, 97.5]).tolist()
    return {"mutant_p_without": without, "median_interval": intervals}


def proximity(table: pd.DataFrame, config: BalancedConfig) -> dict:
    """Nearest reference strategy of each program of the equal groups, by moves played."""
    equal = balanced_sample(table, config)
    return {
        "programs": len(equal),
        "nearest": {k: int(v) for k, v in equal["nearest"].value_counts().items()},
        "exact_tft": int((equal["distance_to_tft"] == 0).sum()),
        "median_distance_to_tft": float(equal["distance_to_tft"].median()),
        "median_distance_to_nearest": float(equal["distance"].median()),
    }


MEASURES = ("score", "self_score", "invaded")


def model_level(table: pd.DataFrame, bar: pd.Series, config: BalancedConfig) -> dict:
    """Each model on its own: gap to the reference, with a bootstrap interval for the median.

    The interval resamples the distinct behaviours of one model. It describes this model under
    this prompt and says nothing about other models.
    """
    out = {}
    for model, group in fresh_sample(table, config).groupby("model"):
        once = group.drop_duplicates("behaviour_id")
        rng = np.random.default_rng(0)
        draws = rng.integers(0, len(once), (10_000, len(once)))
        out[model] = {"programs": len(group), "distinct": len(once)}
        for measure in MEASURES:
            values = once[measure].to_numpy()
            low, high = np.percentile(np.median(values[draws], axis=1), [2.5, 97.5])
            middle = float(np.median(values))
            out[model][measure] = {
                "median": middle, "low": float(low), "high": float(high),
                "gap": middle - float(bar[measure]),
            }  # fmt: skip
    return out


def yields(table: pd.DataFrame, bar: pd.Series, answers: int = 20) -> dict:
    """Out of the first answers of each model, how many give a program that runs, then one that
    does at least as well as GTFT. Every answer counts, those that do not run included."""
    out = {}
    for model, part in table[table["index"] < answers].groupby("model"):
        total = answers * table["condition"].nunique()
        result = binomtest(len(part), total).proportion_ci(method="wilson")
        out[model] = {
            "answers": total, "usable": len(part), "low": result.low, "high": result.high,
            "score": int((part["score"] >= bar["score"]).sum()),
            "self_score": int((part["self_score"] >= bar["self_score"]).sum()),
            "invaded": int((part["invaded"] <= bar["invaded"]).sum()),
        }  # fmt: skip
    return out


def fixation_scale(value: float, population: int = 20, runs: int = 1000) -> dict:
    """What a fixation probability means: the constant advantage that would give it, and the
    standard error of one estimate."""

    def fixation(r: float) -> float:
        return (1 - 1 / r) / (1 - r**-population)

    r = brentq(lambda x: fixation(x) - value, 1 + 1e-9, 3)
    neutral = 1 / population
    return {"advantage": float(r - 1), "standard_error": (neutral * (1 - neutral) / runs) ** 0.5}


def single_strategies(table: pd.DataFrame, config: BalancedConfig, runs: int = 1000) -> dict:
    """Behaviours whose own fixation probability differs from 1/20, Holm correction over all."""
    once = fresh_sample(table, config).drop_duplicates("behaviour_id")["invaded"]
    p = [binomtest(round(x * runs), runs, 1 / 20).pvalue for x in once]
    clear = holm(np.array(p)) < 0.05
    return {"weaker": int((clear & (once > 1 / 20)).sum()),
            "stronger": int((clear & (once < 1 / 20)).sum()), "behaviours": len(once)}  # fmt: skip
