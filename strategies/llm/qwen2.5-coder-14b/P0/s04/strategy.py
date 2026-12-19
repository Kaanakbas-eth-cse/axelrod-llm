import axelrod
import random

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Start by cooperating
        last_move = opponent.history[-1]
        if last_move == axelrod.Action.C:
            return axelrod.Action.C
        else:
            # Probability of forgiveness decreases with the match length
            forgiveness_prob = 1.0 / len(self.history)
            if self._random.random() < forgiveness_prob:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
