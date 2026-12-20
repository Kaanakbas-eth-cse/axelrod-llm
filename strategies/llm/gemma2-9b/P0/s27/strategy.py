import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D 
        return axelrod.Action(self.history[-1] if self.history[-1] == opponent.history[-1] else opponent.history[-1])
