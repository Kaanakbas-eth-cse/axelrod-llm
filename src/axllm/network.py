"""E4: evolution on graphs, driven by a matrix of mean payoffs.

Nodes hold a strategy type. Two update rules: synchronous imitation of the best neighbour
(Nowak and May) and asynchronous pairwise comparison (Fermi). One generation is one
synchronous update, or as many pairwise comparisons as there are nodes.
"""

from dataclasses import dataclass
from itertools import product

import networkx as nx
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from numba import njit, prange
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

from axllm.config import NetworkConfig
from axllm.payoff_matrix import compute_payoffs
from axllm.registry import Spec, classical_specs, llm_specs
from axllm.seeds import derive_seed


@dataclass(frozen=True)
class Graph:
    """Compressed sparse rows: neighbours of u are indices[indptr[u]:indptr[u + 1]]."""

    indptr: np.ndarray
    indices: np.ndarray

    @property
    def n(self) -> int:
        return len(self.indptr) - 1

    @property
    def degree(self) -> np.ndarray:
        return np.diff(self.indptr)


def _from_adjacency(matrix) -> Graph:
    matrix = csr_matrix(matrix)
    matrix.sort_indices()
    return Graph(matrix.indptr.astype(np.int64), matrix.indices.astype(np.int64))


def torus(side: int, moore: bool) -> Graph:
    u = np.arange(side * side)
    row, col = np.divmod(u, side)
    steps = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    if moore:
        steps += [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    v = np.concatenate([(row + dr) % side * side + (col + dc) % side for dr, dc in steps])
    data = np.ones(len(v))
    return _from_adjacency(csr_matrix((data, (np.tile(u, len(steps)), v)), (len(u), len(u))))


def build_graph(name: str, n: int, seed: int) -> Graph:
    """Graph families of section 7.2. Random graphs are redrawn for each seed."""
    side = int(round(n**0.5))
    if name in ("von_neumann", "moore"):
        if side * side != n:
            raise ValueError("the torus needs a square number of nodes")
        return torus(side, name == "moore")
    if name.startswith("small_world_"):
        p = float(name.removeprefix("small_world_"))
        graph = nx.connected_watts_strogatz_graph(n, 4, p, seed=seed)
    elif name == "scale_free":
        graph = nx.barabasi_albert_graph(n, 2, seed=seed)
    elif name == "complete":
        return _from_adjacency(np.ones((n, n)) - np.eye(n))
    else:
        raise ValueError(f"unknown graph: {name}")
    return _from_adjacency(nx.to_scipy_sparse_array(graph, nodelist=range(n)))


def invader_nodes(name: str, graph: Graph, size: int) -> np.ndarray:
    """Where invaders start: a square on the torus, the hubs of a scale-free graph, and a
    connected ball around node 0 elsewhere (a small-world graph has no marked hubs)."""
    if name in ("von_neumann", "moore"):
        side, edge = int(round(graph.n**0.5)), int(round(size**0.5))
        start = (side - edge) // 2
        rows = np.arange(start, start + edge)
        return (rows[:, None] * side + rows[None, :]).ravel()
    if name == "scale_free":
        return np.argsort(-graph.degree, kind="stable")[:size]
    seen, queue = [0], [0]
    while len(seen) < size:
        u = queue.pop(0)
        for v in graph.indices[graph.indptr[u] : graph.indptr[u + 1]]:
            if v not in seen and len(seen) < size:
                seen.append(int(v))
                queue.append(int(v))
    return np.array(seen)


@njit(cache=True)
def _neighbour_counts(indptr, indices, types, k):
    counts = np.zeros((types.size, k), np.int64)
    for u in range(types.size):
        for e in range(indptr[u], indptr[u + 1]):
            counts[u, types[indices[e]]] += 1
    return counts


@njit(cache=True)
def _payoff(counts, types, matrix, u, averaged, with_self):
    total, degree = 0.0, 0
    for t in range(matrix.shape[0]):
        total += counts[u, t] * matrix[types[u], t]
        degree += counts[u, t]
    if with_self:
        total += matrix[types[u], types[u]]
        degree += 1
    return total / degree if averaged else total


@njit(cache=True)
def _record(counts, types, coop, shares, cooperation, g):
    links, total = 0, 0.0
    for u in range(types.size):
        shares[g, types[u]] += 1
        for t in range(coop.shape[0]):
            links += counts[u, t]
            total += counts[u, t] * coop[types[u], t]
    shares[g] /= types.size
    cooperation[g] = total / links


@njit(cache=True)
def _move(indptr, indices, counts, types, u, new):
    for e in range(indptr[u], indptr[u + 1]):
        counts[indices[e], types[u]] -= 1
        counts[indices[e], new] += 1
    types[u] = new


@njit(cache=True)
def _evolve(
    indptr, indices, start, matrix, coop, beta, averaged, with_self, mutation, generations, seed
):
    """``beta < 0`` selects imitation of the best. Returns final types and time series."""
    np.random.seed(seed)
    k, n = matrix.shape[0], start.size
    types = start.copy()
    counts = _neighbour_counts(indptr, indices, types, k)
    shares = np.zeros((generations + 1, k))
    cooperation = np.zeros(generations + 1)
    _record(counts, types, coop, shares, cooperation, 0)
    payoffs = np.zeros(n)
    stop = generations
    for g in range(1, generations + 1):
        changed = False
        if beta < 0:
            for u in range(n):
                payoffs[u] = _payoff(counts, types, matrix, u, averaged, with_self)
            new = types.copy()
            for u in range(n):
                best, ties = payoffs[u], 0  # on a tie, keep one's own strategy
                for e in range(indptr[u], indptr[u + 1]):
                    v = indices[e]
                    if payoffs[v] > best + 1e-12:
                        best, ties, new[u] = payoffs[v], 1, types[v]
                    elif ties > 0 and abs(payoffs[v] - best) <= 1e-12:
                        ties += 1  # several best neighbours: pick one uniformly
                        if np.random.random() < 1 / ties:
                            new[u] = types[v]
                if mutation > 0 and np.random.random() < mutation:
                    new[u] = np.random.randint(k)
            for u in range(n):
                if new[u] != types[u]:
                    _move(indptr, indices, counts, types, u, new[u])
                    changed = True
        else:
            for _ in range(n):
                u = np.random.randint(n)
                if mutation > 0 and np.random.random() < mutation:
                    new_type = np.random.randint(k)
                else:
                    v = indices[np.random.randint(indptr[u], indptr[u + 1])]
                    if types[v] == types[u]:
                        continue
                    mine = _payoff(counts, types, matrix, u, averaged, with_self)
                    theirs = _payoff(counts, types, matrix, v, averaged, with_self)
                    if np.random.random() >= 1 / (1 + np.exp(-beta * (theirs - mine))):
                        continue
                    new_type = types[v]
                if new_type != types[u]:
                    _move(indptr, indices, counts, types, u, new_type)
            changed = True
        _record(counts, types, coop, shares, cooperation, g)
        if mutation == 0 and (shares[g].max() == 1 or not changed):
            stop = g
            for later in range(g + 1, generations + 1):
                shares[later] = shares[g]
                cooperation[later] = cooperation[g]
            break
    return types, shares, cooperation, stop


def evolve(
    graph: Graph,
    start: np.ndarray,
    matrix: np.ndarray,
    coop: np.ndarray,
    beta: float | None,
    generations: int,
    seed: int,
    averaged: bool = True,
    with_self: bool = False,
    mutation: float = 0.0,
):
    """Run one simulation. ``beta=None`` means imitation of the best neighbour."""
    return _evolve(
        graph.indptr, graph.indices, start.astype(np.int64), np.asarray(matrix, float),
        np.asarray(coop, float), -1.0 if beta is None else float(beta), averaged, with_self,
        float(mutation), generations, seed % 2**32,
    )  # fmt: skip


@njit(cache=True)
def graph_moran(indptr, indices, start, matrix, repetitions, seed):
    """Birth-death Moran process on a graph, used to check this module against axelrod.

    The offspring replaces a neighbour of the parent or the parent itself, uniformly.
    Returns how often type 0 takes over.
    """
    np.random.seed(seed)
    n, wins = start.size, 0
    for _ in range(repetitions):
        types = start.copy()
        counts = _neighbour_counts(indptr, indices, types, 2)
        zeros = np.sum(types == 0)
        while 0 < zeros < n:
            fitness = np.zeros(n)
            for u in range(n):
                fitness[u] = _payoff(counts, types, matrix, u, False, False)
            threshold = np.random.random() * fitness.sum()
            parent, running = 0, fitness[0]
            while running < threshold and parent < n - 1:
                parent += 1
                running += fitness[parent]
            choice = np.random.randint(indptr[parent], indptr[parent + 1] + 1)
            child = parent if choice == indptr[parent + 1] else indices[choice]
            if types[child] != types[parent]:
                zeros += 1 if types[parent] == 0 else -1
                _move(indptr, indices, counts, types, child, types[parent])
        wins += zeros == n
    return wins


@njit(parallel=True, cache=True)
def exact_graph_fixation(indptr, indices, matrix, tolerance=1e-9):
    """Probability that type 0 takes over, for every starting state of a small graph.

    Bit u of a state is set when node u has type 0. Solves the linear system of the process
    simulated by ``graph_moran`` by iteration, so it is only practical up to about 20 nodes.
    """
    n = indptr.size - 1
    size = 1 << n
    current = np.zeros(size)
    current[size - 1] = 1.0
    change = np.ones(size)
    while change.max() > tolerance:
        following = current.copy()
        change[:] = 0.0
        for state in prange(1, size - 1):
            total = value = 0.0
            for u in range(n):
                begin, end = indptr[u], indptr[u + 1]
                kind = 1 - ((state >> u) & 1)
                fitness = 0.0
                for e in range(begin, end):
                    fitness += matrix[kind, 1 - ((state >> indices[e]) & 1)]
                weight = fitness / (end - begin + 1)  # one more choice: the parent itself
                for e in range(begin, end):
                    v = indices[e]
                    if 1 - ((state >> v) & 1) != kind:
                        total += weight
                        value += weight * current[state ^ (1 << v)]
            following[state] = value / total
            change[state] = abs(following[state] - current[state])
        current = following
    return current


def largest_cluster(graph: Graph, types: np.ndarray, kind: int) -> float:
    """Share of all nodes in the largest connected group of one type."""
    nodes = np.flatnonzero(types == kind)
    if len(nodes) == 0:
        return 0.0
    data = np.ones(len(graph.indices))
    adjacency = csr_matrix((data, graph.indices, graph.indptr), (graph.n, graph.n))
    _, labels = connected_components(adjacency[nodes][:, nodes], directed=False)
    return float(np.bincount(labels).max() / graph.n)


def select_specs(config: NetworkConfig) -> list[Spec]:
    """Classical subset, plus the median and the best LLM strategy of each group in E1."""
    from axllm.runinfo import latest_run

    specs = classical_specs(config.classical)
    candidates = {s.id: s for s in llm_specs(config.llm_root)}
    if not candidates:
        return specs
    run = latest_run("e1", config.results_root)
    if run is None:
        raise RuntimeError("run e1 first: e4 picks strategies from its ranking")
    table = pd.read_csv(run / "ranking.csv")
    table = table[(table["variant"] == "fixed") & (table["noise"] == 0)]
    table = table[table["strategy"].isin(candidates)]
    for _, group in table.groupby(["model", "condition"]):
        ordered = group.sort_values("score", ascending=False)["strategy"].tolist()
        for name in dict.fromkeys([ordered[0], ordered[(len(ordered) - 1) // 2]]):
            specs.append(candidates[name])
    return specs


def _condition(config, names, matrix, coop, noise, graph_name, beta, averaged, scenario):
    """All repetitions of one condition. ``scenario`` is None or (invader, resident)."""
    kinds = list(range(len(names))) if scenario is None else list(scenario)
    sub, sub_coop = matrix[np.ix_(kinds, kinds)], coop[np.ix_(kinds, kinds)]
    label = {
        "noise": noise,
        "graph": graph_name,
        "rule": "imitation" if beta is None else f"fermi_{beta:g}",
        "payoff": "mean" if averaged else "sum",
        "scenario": "mix" if scenario is None else "invasion",
        "invader": "" if scenario is None else names[scenario[0]],
        "resident": "" if scenario is None else names[scenario[1]],
    }
    rows, total = [], np.zeros((config.generations + 1, len(kinds)))
    cooperation = np.zeros(config.generations + 1)
    for r in range(config.repetitions):
        graph = build_graph(graph_name, config.nodes, derive_seed(config.name, graph_name, r))
        seed = derive_seed(config.name, *label.values(), r)
        if scenario is None:
            balanced = np.arange(graph.n) % len(kinds)
            start = np.random.default_rng(seed).permutation(balanced)
        else:
            start = np.ones(graph.n, int)
            start[invader_nodes(graph_name, graph, config.invaders)] = 0
        types, shares, coops, stop = evolve(
            graph, start, sub, sub_coop, beta, config.generations, seed, averaged,
            mutation=config.mutation,
        )  # fmt: skip
        total += shares
        cooperation += coops
        for position, kind in enumerate(kinds):
            rows.append(
                label
                | {
                    "repetition": r,
                    "strategy": names[kind],
                    "share": shares[-1, position],
                    "largest_cluster": largest_cluster(graph, types, position),
                    "cooperation": coops[-1],
                    "generations": stop,
                }
            )
    series = pd.DataFrame(total / config.repetitions, columns=[names[k] for k in kinds])
    series = series.rename_axis("generation").reset_index()
    series = series.melt("generation", var_name="strategy", value_name="share")
    series["cooperation"] = np.tile(cooperation / config.repetitions, len(kinds))
    return rows, series.assign(**label)


def run_networks(config: NetworkConfig) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Final state of every run, and mean trajectories of the mixed populations."""
    specs = select_specs(config)
    names = [s.id for s in specs]
    defector = names.index("Defector")
    others = [i for i in range(len(names)) if i != defector]
    scenarios = [None, *[(i, defector) for i in others], *[(defector, i) for i in others]]
    rules = ([None] if config.imitation else []) + config.betas
    payoffs = {
        noise: compute_payoffs(specs, noise, config.turns, config.payoff_repetitions, config.jobs)
        for noise in config.noise
    }
    settings = [(g, True) for g in config.graphs] + [(g, False) for g in config.sum_graphs]
    results = Parallel(n_jobs=config.jobs)(
        delayed(_condition)(
            config, names, payoffs[noise].mean, payoffs[noise].coop, noise, graph, beta, averaged,
            scenario,
        )
        for noise, (graph, averaged), beta, scenario in product(
            config.noise, settings, rules, scenarios
        )
    )  # fmt: skip
    runs = pd.DataFrame([row for rows, _ in results for row in rows])
    series = pd.concat([s for _, s in results if s["scenario"].iloc[0] == "mix"])
    return runs, series.reset_index(drop=True)


def summarise_invasions(runs: pd.DataFrame) -> pd.DataFrame:
    """Share of the invader at the end, how often it vanished and how often it took over."""
    from axllm.analysis import bootstrap_ci

    table = runs[(runs["scenario"] == "invasion") & (runs["strategy"] == runs["invader"])]
    keys = ["noise", "graph", "rule", "payoff", "invader", "resident"]
    rows = []
    for key, group in table.groupby(keys):
        share = group["share"].to_numpy()
        low, high = bootstrap_ci(share)
        rows.append([*key, share.mean(), low, high, (share == 0).mean(), (share == 1).mean(),
                     group["cooperation"].mean()])  # fmt: skip
    columns = [*keys, "share", "low", "high", "extinct", "takeover", "cooperation"]
    return pd.DataFrame(rows, columns=columns)


def summarise_mixes(runs: pd.DataFrame) -> pd.DataFrame:
    from axllm.analysis import bootstrap_ci

    table = runs[runs["scenario"] == "mix"]
    keys = ["noise", "graph", "rule", "payoff", "strategy"]
    rows = []
    for key, group in table.groupby(keys):
        low, high = bootstrap_ci(group["share"].to_numpy())
        rows.append([*key, group["share"].mean(), low, high, group["largest_cluster"].mean(),
                     group["cooperation"].mean()])  # fmt: skip
    columns = [*keys, "share", "low", "high", "largest_cluster", "cooperation"]
    return pd.DataFrame(rows, columns=columns)
