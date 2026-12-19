import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 and len(opponent.history) == 0:
            return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D
        else:
            return axelrod.Action.C if opponent.history[-1] == axelrod.Action.C else axelrod.Action.D
