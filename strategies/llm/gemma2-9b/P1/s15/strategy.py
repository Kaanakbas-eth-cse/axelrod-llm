import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if self.history is None:
            self.history = []
        if opponent.history is None:
            opponent.history = []
        if len(self.history) < 5:
            return axelrod.Action.C
        for i in range(len(self.history) - 1, len(self.history) - 6, -1):
            if self.history[i] == axelrod.Action.D:
                return axelrod.Action.D
        return axelrod.Action.C
