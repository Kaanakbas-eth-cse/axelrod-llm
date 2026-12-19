import axelrod

class LLMStrategy(axelrod.Player):
    """A player who plays Tit for Tat."""

    name = "LLMStrategy"
    classifier = {
        "memory_depth": 1,  # Only remembers the last move of the opponent.
        "stochastic": False,
        "long_run_time": False,
        "inspects_source": False,
        "manipulates_source": False,
        "manipulates_state": False,
        "plays_first": False,
    }

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        return opponent.history[-1]
