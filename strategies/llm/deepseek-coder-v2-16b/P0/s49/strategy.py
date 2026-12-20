import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Check if the opponent's history is long enough to consider past actions
        if len(opponent.history) == 0:
            return axelrod.Action.C  # Cooperate if the opponent has no history

        # Calculate the probability of cooperating based on the opponent's history
        cooperate_prob = 0.9  # Default probability of cooperating
        if len(opponent.history) > 0:
            if opponent.history[-1] == axelrod.Action.D:
                # If the opponent defected in the last round, lower the probability
                cooperate_prob = 0.1
            if len(opponent.history) > 1 and opponent.history[-2] == axelrod.Action.D:
                # If the opponent defected in the previous round, lower the probability further
                cooperate_prob = 0.2

        # Randomly decide to cooperate or defect based on the calculated probability
        if self._random.random() < cooperate_prob:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
