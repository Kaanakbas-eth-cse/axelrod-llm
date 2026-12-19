import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C 
        else:
            if opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C
            elif opponent.history[-1] == axelrod.Action.D:
                return axelrod.Action.D
            else: 
                return axelrod.Action(self._random.random() < 0.1)
