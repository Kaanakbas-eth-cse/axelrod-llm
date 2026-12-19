import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        if opponent.history[-1] == axelrod.Action.C and self.history[-1] == axelrod.Action.D:
            return axelrod.Action.C
        return opponent.history[-1]
