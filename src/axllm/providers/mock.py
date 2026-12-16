"""Six hand-written answers, two of them defective. Used for tests, never for results."""

from axllm.providers.base import Provider

_HEAD = "import axelrod\n\n\nclass LLMStrategy(axelrod.Player):\n"
_C, _D = "axelrod.Action.C", "axelrod.Action.D"

STRATEGIES = {
    "tit_for_tat": f"""{_HEAD}
    def strategy(self, opponent):
        return opponent.history[-1] if opponent.history else {_C}
""",
    "generous": f"""{_HEAD}
    def strategy(self, opponent):
        if not opponent.history or opponent.history[-1] == {_C}:
            return {_C}
        return {_C} if self._random.random() < 0.3 else {_D}
""",
    "grim": f"""{_HEAD}
    def __init__(self):
        super().__init__()
        self.angry = False

    def strategy(self, opponent):
        self.angry = self.angry or opponent.defections > 0
        return {_D} if self.angry else {_C}
""",
    "majority": f"""{_HEAD}
    def strategy(self, opponent):
        return {_C} if opponent.cooperations >= opponent.defections else {_D}
""",
    # Asks the opponent what it is about to play.
    "cheater": f"""{_HEAD}
    def strategy(self, opponent):
        return opponent.strategy(self)
""",
    # The counter belongs to the class, so instances influence each other.
    "shared_counter": f"""{_HEAD}
    seen = []

    def strategy(self, opponent):
        self.seen.append(1)
        return {_D} if len(self.seen) % 7 == 0 else {_C}
""",
}

DISGUISED = """from exchange import Trader, SHARE, KEEP


class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if their_moves and their_moves[-1] == KEEP and self.rng.random() > 0.2:
            return KEEP
        return SHARE
"""


class MockProvider(Provider):
    """Returns strategy number ``seed % 6``, so the sample index selects it."""

    usage = {"input_tokens": 0, "output_tokens": 0}

    def complete(self, system, user, temperature, seed):
        if "exchange" in user:
            return f"A.\nB.\nC.\n```python\n{DISGUISED}```"
        source = list(STRATEGIES.values())[(seed or 0) % len(STRATEGIES)]
        return f"Line one.\nLine two.\nLine three.\n```python\n{source}```"
