import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C
        return axelrod.Action.D if opponent.history[-1] == axelrod.Action.D else axelrod.Action.C
