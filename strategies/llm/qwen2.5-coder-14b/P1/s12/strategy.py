import random
import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.random_factor = 0.05  # Probability of random defection

    def strategy(self, opponent):
        if not self.history:  # First move is always cooperate
            return axelrod.Action.C
        # Mirror opponent's last move with a small chance of random defection
        last_opponent_move = opponent.history[-1]
        if random.random() < self.random_factor:
            return axelrod.Action.D
        return last_opponent_move
