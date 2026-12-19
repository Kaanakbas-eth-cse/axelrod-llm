import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        'memory_depth': float('inf'),
        'stochastic': True,
        'makes_use_of': ['opponent_history'],
        'long_run_time': False,
        'manipulates_state': False,
        'manipulates_dynamics': False
    }

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axl.Action.C
        elif self.history[-1] == axl.Action.D:
            return axl.Action.D if self._random.random() < 0.1 else axl.Action.C
        else:
            return opponent.history[-1]
