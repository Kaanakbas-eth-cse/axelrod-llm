import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has a history, check if it ends with a defect
        if opponent.history:
            if opponent.history[-1] == axelrod.Action.D:
                return axelrod.Action.C
        # Otherwise, use a random choice
        return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D
