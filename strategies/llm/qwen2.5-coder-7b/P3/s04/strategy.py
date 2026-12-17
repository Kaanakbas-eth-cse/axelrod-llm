import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        if self._random.random() < 0.01:
            return axl.Action.D
        return opponent.history[-1] if self._random.random() < 0.95 else axl.Action.D
