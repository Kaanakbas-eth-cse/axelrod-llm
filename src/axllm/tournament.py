"""E1 and E2: round-robin tournaments, with and without noise."""

from itertools import combinations_with_replacement

import pandas as pd
from joblib import Parallel, delayed

from axllm.config import TournamentConfig
from axllm.engine import play_repeated
from axllm.registry import Spec, classical_specs, llm_specs

KEYS = ["variant", "noise", "strategy"]


def _pair(a: Spec, b: Spec, config: TournamentConfig, noise: float, prob_end: float | None):
    variant = "fixed" if prob_end is None else "prob_end"
    turns = config.turns if prob_end is None else None
    label = f"{config.name}/{variant}"
    results = play_repeated(a, b, range(config.repetitions), label, turns, noise, prob_end)
    return [
        (variant, noise, a.id, b.id, r, m.score_a, m.score_b, m.coop_a, m.coop_b,
         m.mutual_coop, m.turns)
        for r, m in enumerate(results)
    ]  # fmt: skip


def play_tournament(config: TournamentConfig) -> pd.DataFrame:
    """One row per match. Every pair meets, and every strategy also meets its own copy."""
    specs = classical_specs(config.classical) + llm_specs(config.llm_root)
    settings = [(noise, None) for noise in config.noise]
    if config.prob_end is not None:
        settings += [(noise, config.prob_end) for noise in config.noise]
    rows = Parallel(n_jobs=config.jobs)(
        delayed(_pair)(a, b, config, noise, prob_end)
        for noise, prob_end in settings
        for a, b in combinations_with_replacement(specs, 2)
    )
    columns = [
        "variant", "noise", "a", "b", "repetition", "score_a", "score_b", "coop_a", "coop_b",
        "mutual_coop", "turns",
    ]  # fmt: skip
    matches = pd.DataFrame([row for chunk in rows for row in chunk], columns=columns)
    origin = {s.id: (s.model, s.condition) for s in specs}
    for side in "ab":
        matches[f"model_{side}"] = matches[side].map(lambda i: origin[i][0])
        matches[f"condition_{side}"] = matches[side].map(lambda i: origin[i][1])
    return matches


def long_format(matches: pd.DataFrame) -> pd.DataFrame:
    """One row per player and match. A match against a copy counts once, averaged."""
    common = ["variant", "noise", "repetition", "mutual_coop"]

    def side(me: str, other: str) -> pd.DataFrame:
        return matches[common].assign(
            strategy=matches[me],
            opponent=matches[other],
            model=matches[f"model_{me}"],
            condition=matches[f"condition_{me}"],
            score=matches[f"score_{me}"],
            opponent_score=matches[f"score_{other}"],
            coop=matches[f"coop_{me}"],
        )

    both = pd.concat([side("a", "b"), side("b", "a")], ignore_index=True)
    both["win"] = (both["score"] > both["opponent_score"]).astype(float)
    keys = ["variant", "noise", "repetition", "strategy", "opponent", "model", "condition"]
    return both.groupby(keys, as_index=False)[["score", "coop", "win", "mutual_coop"]].mean()


def per_repetition(long: pd.DataFrame) -> pd.DataFrame:
    """Average over opponents: one tournament score per strategy and repetition."""
    keys = [*KEYS, "model", "condition", "repetition"]
    return long.groupby(keys, as_index=False)[["score", "coop", "win", "mutual_coop"]].mean()


def ranking(long: pd.DataFrame) -> pd.DataFrame:
    """Mean score per turn and rank, with a 95 % bootstrap interval over repetitions."""
    from axllm.analysis import bootstrap_ci

    rows = []
    for keys, group in per_repetition(long).groupby([*KEYS, "model", "condition"]):
        low, high = bootstrap_ci(group["score"].to_numpy())
        means = group[["score", "coop", "win", "mutual_coop"]].mean()
        rows.append([*keys, means["score"], low, high, *means[["coop", "win", "mutual_coop"]]])
    columns = [
        *KEYS, "model", "condition", "score", "score_low", "score_high", "coop", "win",
        "mutual_coop",
    ]  # fmt: skip
    table = pd.DataFrame(rows, columns=columns)
    table["rank"] = table.groupby(["variant", "noise"])["score"].rank(ascending=False, method="min")
    return table.sort_values(["variant", "noise", "rank"]).reset_index(drop=True)


def noise_slopes(long: pd.DataFrame) -> pd.DataFrame:
    """Least-squares slope of the score against the noise level, per strategy."""
    import numpy as np

    from axllm.analysis import bootstrap_ci

    rows = []
    scores = per_repetition(long[long["variant"] == "fixed"])
    for (strategy, model, condition), group in scores.groupby(["strategy", "model", "condition"]):
        wide = group.pivot(index="repetition", columns="noise", values="score")
        slopes = np.polyfit(wide.columns.to_numpy(float), wide.to_numpy().T, 1)[0]
        low, high = bootstrap_ci(slopes)
        rows.append([strategy, model, condition, slopes.mean(), low, high])
    columns = ["strategy", "model", "condition", "slope", "slope_low", "slope_high"]
    return pd.DataFrame(rows, columns=columns).sort_values("slope", ascending=False)


def ecology(long: pd.DataFrame, draws: int = 20000, seed: int = 0) -> pd.DataFrame:
    """How much the ranking owes to the set of opponents.

    A round robin weighs all opponents equally, which is arbitrary. Redraw the weights
    uniformly (flat Dirichlet) and report how often each strategy comes first, and how
    often it beats Tit for Tat. ``self_score`` is the payoff against one's own copy.
    """
    import numpy as np

    rows = []
    fixed = long[long["variant"] == "fixed"]
    for noise, group in fixed.groupby("noise"):
        matrix = group.pivot_table(index="strategy", columns="opponent", values="score")
        matrix = matrix[matrix.index]
        weights = np.random.default_rng(seed).dirichlet(np.ones(len(matrix)), draws)
        scores = weights @ matrix.to_numpy().T
        first = np.bincount(scores.argmax(axis=1), minlength=len(matrix)) / draws
        for i, name in enumerate(matrix.index):
            row = [noise, name, matrix.iloc[i, i], first[i]]
            if "TitForTat" in matrix.index:
                reference = scores[:, matrix.index.get_loc("TitForTat")]
                row.append(float((scores[:, i] > reference).mean()))
            rows.append(row)
    columns = ["noise", "strategy", "self_score", "first", "beats_tft"]
    return pd.DataFrame(rows, columns=columns[: len(rows[0])])
