import axelrod
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.forgiveness_rate = 0.2  # Probability of forgiving a defection

    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Start with cooperation

        last_opponent_move = opponent.history[-1]
        if last_opponent_move == axelrod.Action.D:
            # Decide to forgive with some probability
            if self._random.random() < self.forgiveness_rate:
                return axelrod.Action.C
        return last_opponent_move  # Mirror the opponent's last action
