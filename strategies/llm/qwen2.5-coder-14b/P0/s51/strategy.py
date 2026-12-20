import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        else:
            last_opponent_move = opponent.history[-1]
            if random.random() < 0.01:  # Small chance to defect randomly
                return axelrod.Action.D
            return last_opponent_move
