import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) > 0 and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        return axelrod.Action.C
