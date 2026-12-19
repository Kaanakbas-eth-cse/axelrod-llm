import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 and len(opponent.history) == 0:
            return axelrod.Action.C
        else:
            if opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
