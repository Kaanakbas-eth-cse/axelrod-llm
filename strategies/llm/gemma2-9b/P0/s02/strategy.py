import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  
        else:
            if self._random.random() < 0.1:
                return axelrod.Action.D
            return axelrod.Action(opponent.history[-1])
