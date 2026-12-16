"""Statistics used across experiments."""

import numpy as np
import pandas as pd
from scipy.stats import kruskal, mannwhitneyu


def bootstrap_ci(values: np.ndarray, samples: int = 5000, level: float = 0.95, seed: int = 0):
    """Percentile bootstrap interval for the mean."""
    values = np.asarray(values, float)
    if len(values) < 2 or np.ptp(values) == 0:
        return float(values.mean()), float(values.mean())
    draws = np.random.default_rng(seed).integers(0, len(values), (samples, len(values)))
    tail = (1 - level) / 2
    low, high = np.quantile(values[draws].mean(axis=1), [tail, 1 - tail])
    return float(low), float(high)


def holm(p_values: np.ndarray) -> np.ndarray:
    """Holm's step-down correction for multiple comparisons."""
    p = np.asarray(p_values, float)
    order = np.argsort(p)
    scaled = p[order] * (len(p) - np.arange(len(p)))
    adjusted = np.empty_like(p)
    adjusted[order] = np.minimum(np.maximum.accumulate(scaled), 1)
    return adjusted


def cliffs_delta(x: np.ndarray, y: np.ndarray) -> float:
    """P(x > y) - P(x < y) for random draws from each sample."""
    difference = np.subtract.outer(np.asarray(x, float), np.asarray(y, float))
    return float(np.sign(difference).mean())


def compare_groups(table: pd.DataFrame, group: str, value: str) -> tuple[float, pd.DataFrame]:
    """Kruskal-Wallis over all groups, then Mann-Whitney on pairs with Holm's correction.

    Rows must be strategies, not matches: matches of one strategy are not independent.
    """
    samples = {k: g[value].to_numpy() for k, g in table.groupby(group) if len(g) > 1}
    if len(samples) < 2:
        return float("nan"), pd.DataFrame()
    constant = np.ptp(np.concatenate(list(samples.values()))) == 0
    overall = 1.0 if constant else float(kruskal(*samples.values()).pvalue)
    names = sorted(samples)
    rows = [
        {
            "first": x,
            "second": y,
            "median_first": np.median(samples[x]),
            "median_second": np.median(samples[y]),
            "cliffs_delta": cliffs_delta(samples[x], samples[y]),
            "p_value": float(mannwhitneyu(samples[x], samples[y]).pvalue),
        }
        for i, x in enumerate(names)
        for y in names[i + 1 :]
    ]
    pairs = pd.DataFrame(rows)
    pairs["p_holm"] = holm(pairs["p_value"].to_numpy())
    return overall, pairs
