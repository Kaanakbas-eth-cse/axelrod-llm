import axelrod as axl
import random

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        "memory_depth": float("inf"),  # Tit-for-Tat remembers previous actions
        "stochastic": False,
        "inspects_opponent": False,
        "long_run_time": False,
        "manipulates_state": False,
        "manipulates_opponent": False,
    }

    def strategy(self, opponent: axl.Player) -> axl.Action:
        if not opponent.history:  # First move, cooperate
            return axl.Action.C
        elif opponent.history[-1] == axl.Action.D:  # Opponent defected, defect
            return axl.Action.D
        else:  # Opponent cooperated, cooperate
            return axl.Action.C
