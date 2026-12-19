import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.history = []

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        if opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
