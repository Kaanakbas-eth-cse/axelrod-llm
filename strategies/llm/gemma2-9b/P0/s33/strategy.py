import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()  

    def strategy(self, opponent):
        if len(self.history) == 0 or opponent.history[0] == axelrod.Action.C:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
