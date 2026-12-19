"""One test per static rule."""

import axelrod as axl
import pytest

from axllm.providers.mock import DISGUISED, STRATEGIES
from axllm.sandbox import TRADER, check_source, load_class, uses_randomness

TEMPLATE = """import axelrod
import math
{top}

class LLMStrategy(axelrod.Player):
    def helper(self, other):
        {helper}

    def strategy(self, opponent):
        {body}
        return axelrod.Action.C
"""


def rules(body="pass", helper="pass", top=""):
    return {v.rule for v in check_source(TEMPLATE.format(body=body, helper=helper, top=top))}


def test_template_is_accepted():
    assert rules() == set()


@pytest.mark.parametrize(
    ("body", "rule"),
    [
        ("opponent.strategy(self)", "opponent_attribute"),
        ("opponent._history", "opponent_attribute"),
        ("opponent.name", "opponent_attribute"),
        ("other = opponent", "opponent_escape"),
        ("getattr(opponent, 'strategy')", "opponent_escape"),
        ("[opponent][0].strategy(self)", "opponent_escape"),
        ("setattr(opponent, 'x', 1)", "forbidden_call"),
        ("open('x')", "forbidden_call"),
        ("exec('1')", "forbidden_call"),
        ("eval('1')", "forbidden_call"),
        ("compile('1', '', 'eval')", "forbidden_call"),
        ("globals()", "forbidden_call"),
        ("print(1)", "forbidden_call"),
        ("__import__('os')", "dunder"),
        ("self.__class__", "dunder"),
        ("getattr(self, '__class__')", "dynamic_attribute"),
        ("getattr(self, 'a' + 'b')", "dynamic_attribute"),
        ("opponent.history.append(1)", "history_mutation"),
        ("self.history.pop()", "history_mutation"),
        ("axelrod.Match([], 1)", "forbidden_axelrod_name"),
        ("axelrod.MindReader()", "forbidden_axelrod_name"),
        ("axelrod.Player.name = 'x'", "library_mutation"),
        ("global x", "global_statement"),
    ],
)
def test_forbidden_body(body, rule):
    assert rule in rules(body)


@pytest.mark.parametrize(
    ("top", "rule"),
    [
        ("import os", "forbidden_import"),
        ("from subprocess import run", "forbidden_import"),
        ("from . import x", "forbidden_import"),
        ("from axelrod import Match", "forbidden_axelrod_name"),
        ("from random import Random\nr = Random(3)", "unseeded_random"),
        ("import random\nr = random.Random(3)", "unseeded_random"),
        ("import random\nr = random.SystemRandom()", "unseeded_random"),
    ],
)
def test_forbidden_top_level(top, rule):
    assert rule in rules(top=top)


def test_opponent_is_followed_into_helpers():
    assert rules("self.helper(opponent)", "return other.history[-1:]") == set()
    assert "opponent_attribute" in rules("self.helper(opponent)", "return other.strategy(self)")
    assert "opponent_attribute" in rules("self.helper(other=opponent)", "return other.name")


@pytest.mark.parametrize(
    "body",
    [
        "super().__init__()",
        "getattr(self, 'mood', 0)",
        "len(opponent.history) + opponent.defections",
        "axelrod.TitForTat()",
    ],
)
def test_allowed_constructs(body):
    assert rules(body) == set()


def test_contract():
    assert check_source("x = (")[0].rule == "syntax_error"
    assert check_source("x = 1")[0].rule == "missing_class"
    assert check_source("class LLMStrategy:\n    pass")[0].rule == "wrong_base_class"
    source = "import axelrod\nclass LLMStrategy(axelrod.Player):\n    pass"
    assert check_source(source)[0].rule == "missing_method"


def test_disguised_contract():
    assert check_source(DISGUISED, TRADER) == []
    assert check_source("import axelrod\n" + DISGUISED, TRADER)[0].rule == "forbidden_import"


def test_loading_refuses_unchecked_code():
    with pytest.raises(ValueError, match="opponent_attribute"):
        load_class(STRATEGIES["cheater"])


def test_randomness_detection():
    assert uses_randomness(STRATEGIES["generous"])
    assert not uses_randomness(STRATEGIES["tit_for_tat"])
    assert uses_randomness(DISGUISED)


def test_own_generator_is_the_controlled_one():
    source = DISGUISED.replace(
        "class MyTrader", "import random\nOWN = random.Random()\n\nclass MyTrader", 1
    )
    assert check_source(source, TRADER) == []
    cls, rng = load_class(source, TRADER)
    assert cls.decide.__globals__["OWN"] is rng


def test_histories_read_like_lists():
    C, D = axl.Action.C, axl.Action.D
    history = axl.history.History([C, D, C], [C, C, C])
    assert history.count(C) == 2
    assert history.index(D) == 1
    assert history + history == [C, D, C, C, D, C]
    assert [D] + history == [D, C, D, C]
