import axelrod
import random

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        if not self.history:  # First move is always cooperate
            return axelrod.Action.C
        last_opponent_move = opponent.history[-1]
        if last_opponent_move == axelrod.Action.C:
            return axelrod.Action.C
        else:
            # Randomly defect with a small probability to break cycles
            if self._random.random() < 0.05:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
