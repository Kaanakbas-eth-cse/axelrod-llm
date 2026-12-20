import axelrod as axl
import math

class LLMStrategy(axl.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_prob = 0.5  # Initial probability of cooperating

    def strategy(self, opponent):
        if not opponent.history:
            return axl.Action.C  # Start with Cooperate

        # Update cooperation probability based on opponent's recent behavior
        recent_opponent_cooperations = opponent.history.count(axl.Action.C) / len(opponent.history)
        self.cooperation_prob = (1 - self.cooperation_prob) * 0.1 + 0.9 * recent_opponent_cooperations

        # Randomly decide to cooperate or defect based on the updated probability
        return axl.Action.C if self._random.random() < self.cooperation_prob else axl.Action.D
