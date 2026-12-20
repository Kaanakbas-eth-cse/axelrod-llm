import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return axelrod.Action.C
        for i in range(len(opponent.history)):
            if opponent.history[i] == axelrod.Action.D:
                return axelrod.Action.D
        return axelrod.Action.C
