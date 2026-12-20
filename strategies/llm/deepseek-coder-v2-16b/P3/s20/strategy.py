import axelrod
import random
import math

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) < 100:
            if len(opponent.history) == 0:
                return axelrod.Action.C
            else:
                return opponent.history[-1]
        else:
            return axelrod.Action.D
