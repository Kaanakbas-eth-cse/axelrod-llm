from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM"

    def strategy(self, opponent):
        history = self.history + opponent.history
        cooperations = sum(1 for _ in history if _ == Action.C)
        defections = len(history) - cooperations

        if defections >= 3 * cooperations:
            return Action.D
        elif defections >= cooperations:
            return Action.C
        else:
            r = self._random.random()
            return Action.C if r <= 0.2 + 0.8 * (cooperations / defections) else Action.D
