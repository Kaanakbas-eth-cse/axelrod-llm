import axelrod as axl

from axllm.engine import play_actions, play_repeated
from axllm.registry import CLASSICAL, Spec, classical_specs


def test_axelrod_version():
    assert axl.__version__ == "4.14.0"


def test_reference_set_is_complete():
    assert len(CLASSICAL) == 14
    assert len(classical_specs()) == 14


def test_known_match_scores():
    result = play_repeated(Spec("TitForTat"), Spec("Defector"), range(3), "t", turns=10)
    assert result[0].score_a == 0.9  # one sucker's payoff, then nine mutual defections
    assert result[0].score_b == 1.4
    assert result[0] == result[2]


def test_same_seed_same_match():
    a, b = Spec("Random"), Spec("GTFT")
    assert play_actions(a, b, 5, 100, 0.1) == play_actions(a, b, 5, 100, 0.1)
    assert play_actions(a, b, 5, 100, 0.1) != play_actions(a, b, 6, 100, 0.1)


def test_players_cannot_see_length_or_noise():
    from axllm.engine import HIDDEN

    assert HIDDEN["length"] == float("inf") and HIDDEN["noise"] == 0
