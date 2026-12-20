import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if self.history[-10:] == [ax.Action.C] * 10:
            return ax.Action.C
        else:
            return ax.Action.D
