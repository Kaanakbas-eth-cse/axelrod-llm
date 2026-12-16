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
