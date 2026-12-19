import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        'memory_depth': float('inf'),  # Depends on the match length
        'stochastic': True,
        'makes_use_of': [],
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False,
    }

    def __init__(self):
        super().__init__()
        self.defection_threshold = 10  # Adjust based on match length
        self.defection_probability = 0.1  # Probability of defecting after threshold

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        elif opponent.history[-1] == axl.Action.D:
            self.defection_threshold -= 1
            if self.defection_threshold <= 0:
                return axl.Action.D if self._random.random() < self.defection_probability else axl.Action.C
            else:
                return axl.Action.D
        else:
            return axl.Action.C
