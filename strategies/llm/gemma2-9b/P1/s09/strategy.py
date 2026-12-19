import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super(LLMStrategy, self).__init__()

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  
        elif len(opponent.history) == 0:
            return axelrod.Action.C
        else:
            if self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C
            elif self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.D:
                return axelrod.Action.D
            elif self.history[-1] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.D
            elif self.history[-1] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.D:
                return axelrod.Action.D
            else:
                return axelrod.Action.D if self._random.random() < 0.1 else axelrod.Action.C
