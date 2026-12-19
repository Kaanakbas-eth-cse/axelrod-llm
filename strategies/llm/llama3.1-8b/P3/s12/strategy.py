import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperations = 0

    def score(self):
        return self.cooperations

    def strategy(self, opponent):
        # Avoid mistakes by checking if the action was flipped
        if self._random.random() < 0.05:
            if self.last_opponent_action == axelrod.Action.C:
                return axelrod.Action.D
            else:
                return axelrod.Action.C

        # Keep track of past actions
        self.cooperations = len([1 for i, a in enumerate(self.history) if a == axelrod.Action.C and self.opponent_history[i] == axelrod.Action.C])

        # Mix between cooperation and defection
        cooperation_prob = (self.cooperations + 1) / len(self.history)
        if self._random.random() < cooperation_prob:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
