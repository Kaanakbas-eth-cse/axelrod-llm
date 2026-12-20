import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if self.history and self.history[-1] == ax.Action.C:
            return ax.Action.C
        elif self.history and self.history[-1] == ax.Action.D:
            return ax.Action.C if self._random.random() < 0.2 else ax.Action.D
        else:
            return ax.Action.C
