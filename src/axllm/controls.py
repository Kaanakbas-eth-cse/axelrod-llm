"""Checks against known results. They must hold before any new result is read."""

from typing import ClassVar

import axelrod as axl
import numpy as np
from axelrod.graph import Graph as AxelrodGraph
from joblib import Parallel, delayed
from scipy.stats import binomtest

from axllm.engine import GAME
from axllm.moran import _simulate, exact_fixation, simulate_fixation
from axllm.network import build_graph, evolve, exact_graph_fixation, graph_moran
from axllm.payoff_matrix import compute_payoffs
from axllm.registry import classical_specs


def nowak_may(b: float, side: int = 100, generations: int = 400, seed: int = 1) -> float:
    """Long-run share of cooperators on a Moore grid, with self-interaction.

    For 1.8 < b < 2 Nowak and May (1992) report about 0.318, or 12 ln 2 - 8.
    """
    graph = build_graph("moore", side * side, 0)
    start = (np.random.default_rng(seed).random(graph.n) < 0.1).astype(int)  # 1 is D
    matrix, coop = np.array([[1.0, 0.0], [b, 0.0]]), np.array([[1.0, 1.0], [0.0, 0.0]])
    _, shares, _, _ = evolve(graph, start, matrix, coop, None, generations, seed, False, True)
    return float(shares[generations // 2 :, 0].mean())


def neutral_fixation(n: int = 20, repetitions: int = 20000, seed: int = 1):
    """Two labels for the same payoffs: a single mutant should fix with probability 1/n."""
    ones = np.ones(1)
    fixed, _ = _simulate(2 * ones, ones, ones, 2 * ones, n, 1, repetitions, seed)
    test = binomtest(int(fixed.sum()), repetitions, 1 / n)
    return float(fixed.mean()), float(test.pvalue)


def defector_into_cooperator(n: int = 20, repetitions: int = 20000):
    payoffs = compute_payoffs(classical_specs(["Defector", "Cooperator"]), 0.0, jobs=1)
    fixed, _ = simulate_fixation(payoffs, 0, 1, n, repetitions, 1)
    return float(fixed.mean()), exact_fixation(payoffs.mean, 0, 1, n)


class RecalledMatch:
    """Stands in for ``axl.Match`` between Tit for Tat and Defector.

    axelrod's process takes about a minute per run on this problem, because it plays every
    match again at every step. These matches are deterministic, so their scores are played
    once by axelrod and recalled. Selection, births and the graph remain axelrod's.
    """

    scores: ClassVar[dict[tuple[str, str], tuple[float, float]]] = {}

    def __init__(self, players, turns=None, **_):
        key = (players[0].name, players[1].name)
        if key not in self.scores:
            match = axl.Match([p.clone() for p in players], turns=turns, game=GAME)
            match.play()
            self.scores[key] = match.final_score_per_turn()
        self.key = key

    def play(self):
        return None

    def final_score_per_turn(self):
        return self.scores[self.key]


def _axelrod_run(edges: list[tuple[int, int]], start: list[int], seed: int) -> bool:
    players = [axl.TitForTat() if t == 0 else axl.Defector() for t in start]
    process = axl.MoranProcess(
        players,
        turns=200,
        game=GAME,
        interaction_graph=AxelrodGraph(edges),
        seed=seed,
        match_class=RecalledMatch,
    )
    process.play()
    return process.winning_strategy_name == "Tit For Tat"


def cross_validate(graph_name: str, invaders: int, runs: int = 5000, n: int = 20, jobs: int = -2):
    """Tit for Tat against Defector on a small graph: exact value, ours and axelrod's."""
    if graph_name == "cycle":
        u = np.arange(n)
        import networkx as nx

        from axllm.network import _from_adjacency

        graph = _from_adjacency(nx.to_scipy_sparse_array(nx.cycle_graph(n), nodelist=u))
    else:
        graph = build_graph(graph_name, n, 3)
    start = (np.arange(n) >= invaders).astype(np.int64)
    matrix = compute_payoffs(classical_specs(["TitForTat", "Defector"]), 0.0, jobs=1).mean
    many = 200_000
    ours = int(graph_moran(graph.indptr, graph.indices, start, matrix, many, 1))
    exact = float(exact_graph_fixation(graph.indptr, graph.indices, matrix)[(1 << invaders) - 1])
    edges = [
        (int(u), int(v))
        for u in range(n)
        for v in graph.indices[graph.indptr[u] : graph.indptr[u + 1]]
        if u < v
    ]
    wins = Parallel(n_jobs=jobs)(
        delayed(_axelrod_run)(edges, start.tolist(), seed) for seed in range(runs)
    )
    return {
        "graph": graph_name,
        "start": invaders,
        "exact": exact,
        "ours": ours / many,
        "p_ours": float(binomtest(ours, many, exact).pvalue),
        "axelrod": sum(wins) / runs,
        "axelrod_runs": runs,
        "p_axelrod": float(binomtest(int(sum(wins)), runs, exact).pvalue),
    }


def run_controls(jobs: int = -2) -> dict:
    neutral, p_neutral = neutral_fixation()
    simulated, exact = defector_into_cooperator()
    return {
        "nowak_may": {
            "theory_1.8_to_2": 12 * np.log(2) - 8,
            "shares": {f"{b:g}": nowak_may(b) for b in (1.3, 1.55, 1.75, 1.85, 1.95, 2.1)},
        },
        "neutral": {"fixation": neutral, "expected": 0.05, "p_value": p_neutral},
        "defector_into_cooperator": {"simulated": simulated, "exact": exact},
        "cross_validation": [
            cross_validate(name, start, jobs=jobs)
            for name, start in (("complete", 2), ("cycle", 4), ("small_world_0.1", 4))
        ],
    }
