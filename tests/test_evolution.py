"""Moran process, networks and statistics against known answers."""

import numpy as np
import pandas as pd
import pytest

from axllm.analysis import bootstrap_ci, cliffs_delta, compare_groups, holm
from axllm.controls import defector_into_cooperator, neutral_fixation, nowak_may
from axllm.moran import exact_fixation
from axllm.network import (
    build_graph,
    evolve,
    exact_graph_fixation,
    graph_moran,
    invader_nodes,
    largest_cluster,
)
from axllm.payoff_matrix import compute_payoffs
from axllm.registry import classical_specs


@pytest.fixture(autouse=True)
def private_cache(tmp_path, monkeypatch):
    monkeypatch.setattr("axllm.payoff_matrix.CACHE", tmp_path)


def test_neutral_mutant_fixes_once_in_n():
    _, p_value = neutral_fixation()
    assert p_value > 0.01


def test_defector_invades_cooperator():
    simulated, exact = defector_into_cooperator(repetitions=5000)
    assert simulated > 4 / 20
    assert simulated == pytest.approx(exact, abs=0.03)


def test_exact_fixation_by_hand():
    # n = 2: the mutant wins with probability f / (f + g).
    matrix = np.array([[1.0, 3.0], [2.0, 1.0]])
    assert exact_fixation(matrix, 0, 1, 2) == pytest.approx(3 / 5)


def test_payoff_matrix_values_and_cache(tmp_path):
    specs = classical_specs(["TitForTat", "Defector", "Random"])
    first = compute_payoffs(specs, 0.0, repetitions=5, jobs=1)
    assert first.mean[0, 0] == 3
    assert first.mean[0, 1] == pytest.approx(199 / 200)
    assert first.mean[1, 0] == pytest.approx(204 / 200)
    assert len(list(tmp_path.glob("*.npz"))) == 1
    again = compute_payoffs(specs, 0.0, repetitions=5, jobs=1)
    assert np.array_equal(first.score, again.score)


@pytest.mark.parametrize(("name", "degree"), [("von_neumann", 4), ("moore", 8), ("complete", 99)])
def test_regular_graphs(name, degree):
    graph = build_graph(name, 100, 0)
    assert set(graph.degree) == {degree}


@pytest.mark.parametrize("name", ["small_world_0.1", "scale_free"])
def test_random_graphs_follow_their_seed(name):
    one, same, other = (build_graph(name, 100, s) for s in (1, 1, 2))
    assert np.array_equal(one.indices, same.indices)
    assert not np.array_equal(one.indices, other.indices)
    assert one.degree.mean() == pytest.approx(4, abs=0.1)


def test_invaders_form_one_group():
    for name in ("von_neumann", "moore", "small_world_0.1"):
        graph = build_graph(name, 900, 1)
        types = np.ones(900, int)
        types[invader_nodes(name, graph, 25)] = 0
        assert (types == 0).sum() == 25
        assert largest_cluster(graph, types, 0) == pytest.approx(25 / 900)


def test_nowak_may_coexistence():
    assert nowak_may(1.85) == pytest.approx(12 * np.log(2) - 8, abs=0.02)


def test_evolution_is_reproducible_and_conserves_nodes():
    graph = build_graph("von_neumann", 100, 0)
    start = np.arange(100) % 3
    matrix = np.random.default_rng(0).random((3, 3)) * 5
    for beta in (None, 1.0):
        runs = [evolve(graph, start, matrix, matrix / 5, beta, 30, 7) for _ in range(2)]
        assert np.array_equal(runs[0][0], runs[1][0])
        assert np.allclose(runs[0][1].sum(axis=1), 1)


def test_incremental_counts_match_a_direct_computation():
    """The last recorded cooperation must equal the one computed from the final grid."""
    graph = build_graph("scale_free", 100, 4)
    rng = np.random.default_rng(1)
    matrix, coop = rng.random((4, 4)) * 5, rng.random((4, 4))
    types, shares, cooperation, _ = evolve(graph, rng.integers(0, 4, 100), matrix, coop, 1.0, 15, 3)
    source = np.repeat(np.arange(100), graph.degree)
    assert cooperation[-1] == pytest.approx(coop[types[source], types[graph.indices]].mean())
    assert np.allclose(shares[-1], np.bincount(types, minlength=4) / 100)


def test_graph_process_agrees_with_the_formula_on_the_complete_graph():
    graph = build_graph("complete", 10, 0)
    matrix = np.array([[3.0, 1.0], [1.2, 1.0]])
    start = np.ones(10, np.int64)
    start[0] = 0
    wins = graph_moran(graph.indptr, graph.indices, start, matrix, 40000, 5) / 40000
    assert wins == pytest.approx(exact_fixation(matrix, 0, 1, 10), abs=0.01)


def test_statistics():
    assert holm([0.01, 0.04, 0.03]).tolist() == pytest.approx([0.03, 0.06, 0.06])
    assert cliffs_delta([3, 4], [1, 2]) == 1
    assert bootstrap_ci([2.0, 2.0]) == (2.0, 2.0)
    low, high = bootstrap_ci(np.arange(100))
    assert low < 49.5 < high
    table = pd.DataFrame({"g": list("aaaabbbb"), "v": [1, 2, 3, 4, 11, 12, 13, 14]})
    overall, pairs = compare_groups(table, "g", "v")
    assert overall < 0.05 and pairs["cliffs_delta"].iloc[0] == -1


def test_exact_graph_fixation_matches_the_formula_and_the_simulation():
    matrix = np.array([[3.0, 1.0], [1.5, 1.0]])
    complete = build_graph("complete", 8, 0)
    by_state = exact_graph_fixation(complete.indptr, complete.indices, matrix)
    assert by_state[1] == pytest.approx(exact_fixation(matrix, 0, 1, 8), abs=1e-7)

    uneven = build_graph("scale_free", 10, 3)
    start = (np.arange(10) >= 3).astype(np.int64)
    exact = exact_graph_fixation(uneven.indptr, uneven.indices, matrix)[0b111]
    wins = graph_moran(uneven.indptr, uneven.indices, start, matrix, 50_000, 1)
    assert wins / 50_000 == pytest.approx(exact, abs=0.009)  # four standard errors
