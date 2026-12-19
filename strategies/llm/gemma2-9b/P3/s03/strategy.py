import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if self.history and opponent.history:
            if opponent.history[-1] == axelrod.Action.D:
                return axelrod.Action.D
            else:
                return axelrod.Action.C
        else:
            return axelrod.Action.C if self._random.random() < 0.95 else axelrod.Action.D
