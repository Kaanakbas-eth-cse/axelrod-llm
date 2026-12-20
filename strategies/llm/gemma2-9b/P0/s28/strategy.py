import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return axelrod.Action.C
        else:
            return axelrod.Action.D if self.history[-1] == axelrod.Action.C else axelrod.Action.C
