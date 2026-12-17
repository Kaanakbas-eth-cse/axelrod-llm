import pandas as pd
import pytest

from axllm.classify import classify
from axllm.config import TournamentConfig
from axllm.registry import Spec, classical_specs
from axllm.tournament import long_format, play_tournament, ranking


def tournament(**options):
    settings = {"name": "t", "llm_root": "none", "repetitions": 5, "jobs": 1} | options
    return play_tournament(TournamentConfig(**settings))


def test_counts_and_symmetry():
    matches = tournament(classical=["TitForTat", "Defector", "Random"], repetitions=3)
    assert len(matches) == 6 * 3
    long = long_format(matches)
    assert (long.groupby(["strategy", "repetition"]).size() == 3).all()


def test_same_configuration_same_results():
    options = {"classical": ["Random", "GTFT", "Prober"], "noise": [0.05], "prob_end": 0.01}
    pd.testing.assert_frame_equal(tournament(**options), tournament(**options))


@pytest.mark.slow
def test_noise_reverses_the_order_of_tft_and_its_forgiving_variants():
    """Acceptance criterion J3, on the reference strategies only."""
    table = ranking(long_format(tournament(noise=[0.0, 0.05], repetitions=10)))
    rank = table.pivot(index="strategy", columns="noise", values="rank")
    assert rank.loc["TitForTat", 0.0] <= 7
    assert rank.loc["GTFT", 0.0] <= 7
    assert rank.loc["GTFT", 0.05] < rank.loc["TitForTat", 0.05]


def test_behaviour_of_known_strategies():
    names = ["TitForTat", "Grudger", "Defector", "Cooperator", "SuspiciousTitForTat"]
    table = classify(classical_specs(names), jobs=1).set_index("strategy")
    assert table.loc["TitForTat", ["nice", "provocable", "forgiving"]].tolist() == [True] * 3
    assert table.loc["TitForTat", "envy"] == 0
    assert table.loc["Grudger", ["nice", "provocable", "forgiving"]].tolist() == [True, True, False]
    assert not table.loc["Defector", "nice"]
    assert table.loc["Defector", "envy"] > 0.8
    assert not table.loc["Cooperator", "provocable"]
    assert table.loc["SuspiciousTitForTat", "nearest"] == "TitForTat"
    assert not table.loc["SuspiciousTitForTat", "nice"]


def test_spec_is_hashable():
    assert len({Spec("TitForTat"), Spec("TitForTat")}) == 1


def test_planned_tests_use_one_row_per_strategy():
    from axllm.llm_study import median_strategies, planned_tests

    panel, behaviour = [], []
    for i in range(10):
        for condition, slope, distance in (("P0", -4 - i, 0.1), ("P3", -i, 0.1), ("P4", -4, 0.5)):
            name = f"m/{condition}/s{i:02d}"
            key = {"strategy": name, "model": "m", "condition": condition}
            panel += [key | {"noise": e, "score": 2.5 + i / 100 + slope * e} for e in (0.0, 0.1)]
            behaviour.append(
                key | {"distance_to_tft": distance + i / 100, "distance_to_forgiving": 0.2}
            )
    gtft = {"strategy": "GTFT", "model": "classical", "condition": "-"}
    panel += [gtft | {"noise": e, "score": 2.6 - 3 * e} for e in (0.0, 0.1)]
    tests = planned_tests(pd.DataFrame(panel), pd.DataFrame(behaviour))
    assert list(tests["n_first"]) == [10, 10, 10, 10]
    assert tests["cliffs_delta"].iloc[0] == -1  # every P0 strategy loses more than GTFT
    assert tests["cliffs_delta"].iloc[3] == 1
    assert (tests["p_holm"] >= tests["p_value"]).all()
    assert tests["p_holm"].iloc[2] == 1
    medians = median_strategies(pd.DataFrame(panel))
    assert medians.set_index("condition").loc["P0", "strategy"] == "m/P0/s05"


def test_a_crash_is_recorded_for_generated_code_only(tmp_path):
    from axllm.llm_study import _guarded

    def crash(spec, noise, config):
        raise ZeroDivisionError("division by zero")

    generated = Spec("m/P0/s00", str(tmp_path), "m", "P0")
    assert _guarded(crash, generated, 0.0, None) == (None, "ZeroDivisionError: division by zero")
    with pytest.raises(ZeroDivisionError):
        _guarded(crash, Spec("TitForTat"), 0.0, None)
