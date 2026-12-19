import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C
        else:
            return axelrod.Action.C if opponent.history[-1] == axelrod.Action.C else axelrod.Action.D
