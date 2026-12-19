import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C 
        else:
            if self._random.random() < 0.01:
                return axelrod.Action.D
            else:
                return axelrod.Action.C if self.history[-1] == axelrod.Action.C else axelrod.Action.D
