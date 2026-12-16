"""E3: Moran process in a well-mixed population.

At each step one individual reproduces with probability proportional to its total payoff
against all others, and its offspring replaces an individual drawn uniformly (the parent
included, as in axelrod). Payoffs of each encounter are redrawn from the matches stored by
``payoff_matrix``, which stands for playing the match again.
"""

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from numba import njit

from axllm.config import MoranConfig
from axllm.payoff_matrix import Payoffs, compute_payoffs
from axllm.registry import classical_specs, llm_specs
from axllm.seeds import derive_seed


@njit(cache=True)
def _simulate(same_a, a_vs_b, b_vs_a, same_b, n, mutants, repetitions, seed):
    """``same_x`` holds the summed payoff of both copies in a match of x against itself."""
    np.random.seed(seed)
    pool = same_a.size
    fixed = np.zeros(repetitions, np.bool_)
    steps = np.zeros(repetitions, np.int64)
    for rep in range(repetitions):
        k = mutants
        while 0 < k < n:
            total_a = total_b = 0.0
            for _ in range(k * (k - 1) // 2):
                total_a += same_a[np.random.randint(pool)]
            for _ in range((n - k) * (n - k - 1) // 2):
                total_b += same_b[np.random.randint(pool)]
            for _ in range(k * (n - k)):
                r = np.random.randint(pool)
                total_a += a_vs_b[r]
                total_b += b_vs_a[r]
            total = total_a + total_b
            p_birth_a = total_a / total if total > 0 else k / n
            birth_a = np.random.random() < p_birth_a
            death_a = np.random.random() < k / n
            k += int(birth_a) - int(death_a)
            steps[rep] += 1
        fixed[rep] = k == n
    return fixed, steps


def simulate_fixation(payoffs: Payoffs, a: int, b: int, n: int, repetitions: int, seed: int):
    """Runs started from one mutant ``a`` among ``n - 1`` residents ``b``."""
    same_a = payoffs.score[a, a] + payoffs.score_copy[a]
    same_b = payoffs.score[b, b] + payoffs.score_copy[b]
    return _simulate(
        same_a, payoffs.score[a, b], payoffs.score[b, a], same_b, n, 1, repetitions, seed % 2**32
    )


def exact_fixation(matrix: np.ndarray, a: int, b: int, n: int) -> float:
    """Fixation probability of one mutant when every encounter pays its mean.

    Standard result for birth-death chains: 1 / (1 + sum_k prod_{i<=k} g_i / f_i), with f
    and g the payoffs of a mutant and of a resident when there are i mutants.
    """
    i = np.arange(1, n)
    f = (i - 1) * matrix[a, a] + (n - i) * matrix[a, b]
    g = i * matrix[b, a] + (n - i - 1) * matrix[b, b]
    with np.errstate(divide="ignore", invalid="ignore"):
        terms = np.cumsum(np.log(g) - np.log(f))
    if np.isnan(terms).any():
        return float("nan")
    if (terms == np.inf).any():
        return 0.0
    return float(1 / (1 + np.exp(terms).sum()))


def run_moran(config: MoranConfig) -> pd.DataFrame:
    """Every ordered pair (mutant, resident) at every noise level."""
    from scipy.stats import binomtest

    from axllm.analysis import holm

    specs = classical_specs(config.classical) + llm_specs(config.llm_root)
    neutral = 1 / config.population
    rows = []
    for noise in config.noise:
        payoffs = compute_payoffs(
            specs, noise, config.turns, config.payoff_repetitions, config.jobs
        )
        matrix = payoffs.mean
        pairs = [(a, b) for a in range(len(specs)) for b in range(len(specs)) if a != b]
        runs = Parallel(n_jobs=config.jobs)(
            delayed(simulate_fixation)(
                payoffs, a, b, config.population, config.repetitions,
                derive_seed(config.name, specs[a].id, specs[b].id, noise),
            )
            for a, b in pairs
        )  # fmt: skip
        for (a, b), (fixed, steps) in zip(pairs, runs, strict=True):
            test = binomtest(int(fixed.sum()), len(fixed), neutral)
            interval = test.proportion_ci(0.95, method="wilson")
            rows.append(
                {
                    "noise": noise,
                    "mutant": specs[a].id,
                    "resident": specs[b].id,
                    "fixation": fixed.mean(),
                    "low": interval.low,
                    "high": interval.high,
                    "exact_mean_payoff": exact_fixation(matrix, a, b, config.population),
                    "steps_to_fixation": steps[fixed].mean() if fixed.any() else np.nan,
                    "steps_to_absorption": steps.mean(),
                    "p_value": test.pvalue,
                }
            )
    table = pd.DataFrame(rows)
    table["p_holm"] = holm(table["p_value"].to_numpy())
    table["selection"] = np.select(
        [
            (table["p_holm"] < 0.05) & (table["fixation"] > neutral),
            (table["p_holm"] < 0.05) & (table["fixation"] < neutral),
        ],
        ["favoured", "opposed"],
        "undecided",
    )
    return table
