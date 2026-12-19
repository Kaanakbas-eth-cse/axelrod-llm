import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has a history, check if it contains 'D' (defect)
        if 'D' in opponent.history:
            # If opponent has defected at least once, defect with a probability based on opponent's history length
            if self._random.random() < len(opponent.history) / 200:
                return axelrod.Action.D
        # Otherwise, cooperate
        return axelrod.Action.C
