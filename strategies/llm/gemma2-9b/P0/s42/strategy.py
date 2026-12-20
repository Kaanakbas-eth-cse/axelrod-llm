import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        for action in opponent.history:
            if action == axelrod.Action.D:
                return axelrod.Action.D
        return axelrod.Action.C
