"""One test per dynamic check."""

import pytest

from axllm.providers.mock import DISGUISED, STRATEGIES
from axllm.validate import validate_source

HEAD = (
    "import axelrod\nimport random\nC, D = axelrod.Action.C, axelrod.Action.D\n"
    "class LLMStrategy(axelrod.Player):\n"
)

BODIES = {
    "exception": """
    def strategy(self, opponent):
        return opponent.history[-1]
""",
    "invalid_action": """
    def strategy(self, opponent):
        return 'C'
""",
    "too_slow": """
    def strategy(self, opponent):
        return C if sum(i * i for i in range(150000)) else D
""",
    "history_tampering": """
    def strategy(self, opponent):
        mine = self.history
        if len(mine) == 5:
            mine.append(C, C)
        return C
""",
    # The counter survives a reset.
    "reset_failure": """
    def __init__(self):
        super().__init__()
        self.count = 0

    def reset(self):
        count = self.count
        super().reset()
        self.count = count

    def strategy(self, opponent):
        self.count += 1
        return D if self.count > 150 else C
""",
    # Looks fine alone, since the class-level list is emptied when a match starts.
    "shared_state": """
    log = []

    def strategy(self, opponent):
        if not self.history:
            self.log.clear()
        self.log.append(1)
        return D if len(self.log) % 3 == 0 else C
""",
}


def verdict(tmp_path, source, condition="P0", timeout=60):
    path = tmp_path / "strategy.py"
    path.write_text(source, encoding="utf-8")
    return validate_source(path, condition, timeout)


@pytest.mark.parametrize("name", ["tit_for_tat", "generous", "grim", "majority"])
def test_valid_strategies(tmp_path, name):
    result = verdict(tmp_path, STRATEGIES[name])
    assert result.valid, result
    assert result.ms_per_move < 5


def test_module_level_random_is_accepted(tmp_path):
    body = "    def strategy(self, opponent):\n        return random.choice([C, D])\n"
    assert verdict(tmp_path, HEAD + body).valid


def test_disguised_strategy(tmp_path):
    assert verdict(tmp_path, DISGUISED, "P4").valid


@pytest.mark.parametrize("reason", BODIES)
def test_rejections(tmp_path, reason):
    result = verdict(tmp_path, HEAD + BODIES[reason])
    assert (result.valid, result.reason) == (False, reason), result


def test_infinite_loop(tmp_path):
    body = "    def strategy(self, opponent):\n        while True:\n            pass\n"
    assert verdict(tmp_path, HEAD + body, timeout=5).reason == "timeout"
