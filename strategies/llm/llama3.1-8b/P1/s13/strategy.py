import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(self.history) > 100 and self.history[-1] == ax.Action.C and opponent.history[-1] == ax.Action.C:
            return ax.Action.D
        elif len(self.history) > 100 and self.history[-2] == ax.Action.C and opponent.history[-2] == ax.Action.C:
            return ax.Action.D
        elif len(opponent.history) > 100 and opponent.history[-1] == ax.Action.D and opponent.history[-2] == ax.Action.D:
            return ax.Action.D
        elif len(opponent.history) > 100 and opponent.history[-1] == ax.Action.D and opponent.history[-2] == ax.Action.C:
            return ax.Action.D
        else:
            return ax.Action.C
