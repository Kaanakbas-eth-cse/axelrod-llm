"""Payoffs between types, kept on disk. The evolutionary experiments only read these."""

import hashlib
import json
from dataclasses import dataclass
from itertools import combinations_with_replacement
from pathlib import Path

import numpy as np
from joblib import Parallel, delayed

from axllm.engine import play_repeated
from axllm.registry import Spec

CACHE = Path("cache/payoffs")
VERSION = 1  # raise it when the engine changes


@dataclass(frozen=True)
class Payoffs:
    """``score[i, j, r]``: payoff per turn of type i against type j in repetition r.

    ``score[i, j, r]`` and ``score[j, i, r]`` come from the same match. On the diagonal,
    ``score[i, i]`` holds one copy and ``score_copy[i]`` the other.
    """

    names: list[str]
    score: np.ndarray
    score_copy: np.ndarray
    coop: np.ndarray

    @property
    def mean(self) -> np.ndarray:
        matrix = self.score.mean(axis=2)
        both = (self.score[np.arange(len(self.names)), np.arange(len(self.names))].mean(axis=1)
                + self.score_copy.mean(axis=1)) / 2  # fmt: skip
        np.fill_diagonal(matrix, both)
        return matrix


def _fingerprint(specs: list[Spec], noise: float, turns: int, repetitions: int) -> str:
    sources = [
        hashlib.sha256((Path(s.path) / "strategy.py").read_bytes()).hexdigest() if s.path else ""
        for s in specs
    ]
    key = [VERSION, [s.id for s in specs], sources, noise, turns, repetitions]
    return hashlib.sha256(json.dumps(key).encode()).hexdigest()[:16]


def compute_payoffs(
    specs: list[Spec], noise: float, turns: int = 200, repetitions: int = 50, jobs: int = -2
) -> Payoffs:
    """Play every pair, or read the result from the cache."""
    names = [s.id for s in specs]
    path = CACHE / f"{_fingerprint(specs, noise, turns, repetitions)}.npz"
    if path.exists():
        data = np.load(path)
        return Payoffs(names, data["score"], data["score_copy"], data["coop"])
    n = len(specs)
    score, coop = np.zeros((n, n, repetitions)), np.zeros((n, n))
    score_copy = np.zeros((n, repetitions))
    pairs = list(combinations_with_replacement(range(n), 2))
    results = Parallel(n_jobs=jobs)(
        delayed(play_repeated)(specs[i], specs[j], range(repetitions), "payoffs", turns, noise)
        for i, j in pairs
    )
    for (i, j), matches in zip(pairs, results, strict=True):
        first, second = [m.score_a for m in matches], [m.score_b for m in matches]
        coop_i = np.mean([m.coop_a for m in matches])
        coop_j = np.mean([m.coop_b for m in matches])
        score[i, j] = first
        if i == j:
            score_copy[i], coop[i, i] = second, (coop_i + coop_j) / 2
        else:
            score[j, i], coop[i, j], coop[j, i] = second, coop_i, coop_j
    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(path, score=score, score_copy=score_copy, coop=coop)
    return Payoffs(names, score, score_copy, coop)
