import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Simple Tit-for-Tat strategy
        if len(self.history) == 0:
            return axelrod.Action.C
        return opponent.history[-1]
