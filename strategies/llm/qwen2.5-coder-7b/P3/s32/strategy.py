import axelrod as axl
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        elif len(self.history) < 200:
            return opponent.history[-1]
        else:
            defect_count = opponent.history.count(axl.Action.D)
            if defect_count > len(opponent.history) / 2:
                return axl.Action.D if self._random.random() < 0.9 else axl.Action.C
            else:
                return axl.Action.C if self._random.random() < 0.9 else axl.Action.D
