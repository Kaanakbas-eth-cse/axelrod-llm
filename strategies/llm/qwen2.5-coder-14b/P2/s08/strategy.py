import axelrod
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.forgiveness_rate = 0.05  # Probability of randomly defecting

    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Start by cooperating
        if self._random.random() < self.forgiveness_rate:
            return axelrod.Action.D  # Randomly defect with a small probability
        return opponent.history[-1]  # Mirror the opponent's last move
