import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        if len(self.history) == 1:
            return axl.Action.D
        if self._random.random() < 0.05:
            return axl.Action.C if self.history[-1] == axl.Action.D else axl.Action.D
        return axl.Action.C if opponent.history[-1] == axl.Action.C else axl.Action.D
