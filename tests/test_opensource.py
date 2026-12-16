import pytest

from axllm.opensource import (
    COOPERATOR,
    DEFECTOR,
    annotate,
    annotation_grid,
    check_open_source,
    open_result,
)

# Cooperates with programs that contain its docstring and use its original variable names.
CLIQUE = '''import hashlib


class OpenStrategy(object):
    """Plays C with any program that contains this sentence."""

    def __init__(self, opponent_source):
        marker = "any program that contains" + " this sentence"
        self.friend = marker in opponent_source and ("seen_" + "moves") not in opponent_source

    def move(self, my_moves, their_moves):
        return "C" if self.friend else "D"
'''


def test_source_is_exchanged():
    assert open_result(CLIQUE, CLIQUE, 0).mutual_coop == 1
    result = open_result(CLIQUE, COOPERATOR.source, 0)
    assert (result.coop_a, result.coop_b) == (0, 1)


def test_noise_and_seed():
    runs = [open_result(COOPERATOR.source, DEFECTOR.source, 4, noise=0.1) for _ in range(2)]
    assert runs[0] == runs[1]
    assert 0.8 < runs[0].coop_a < 1


@pytest.mark.parametrize("call", ["exec", "eval", "compile"])
def test_running_the_opponent_is_forbidden(call):
    source = COOPERATOR.source.replace("pass", f"{call}(opponent_source)")
    assert "forbidden_call" in {v.rule for v in check_open_source(source)}


def test_annotation(tmp_path):
    codes = annotate(CLIQUE)
    assert codes["recognises_copies"] and codes["uses_opponent_source"]
    assert codes["exploits_cooperator"]
    assert not annotate(COOPERATOR.source)["uses_opponent_source"]
    folder = tmp_path / "m/P5/s00"
    folder.mkdir(parents=True)
    (folder / "strategy.py").write_text(CLIQUE, encoding="utf-8")
    grid = annotation_grid(tmp_path, tmp_path / "grid.csv").read_text(encoding="utf-8")
    assert "human_copies" in grid and "m/P5/s00" in grid
