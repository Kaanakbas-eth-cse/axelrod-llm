import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    name = "Suspicious Tit-For-Tat"
    classifier = {
        'memory_depth': 1,
        'stochastic': False,
        'makes_use_of': [],
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }

    def strategy(self, opponent):
        if not opponent.history:  # First move
            return axl.Action.D
        elif opponent.history[-1] == axl.Action.D:  # Opponent defected
            return axl.Action.D
        else:  # Opponent cooperated
            return axl.Action.C
        if self._random.random() < 0.05:  # Randomly flip action
            return axl.Action.C if self._random.choice([True, False]) else axl.Action.D
