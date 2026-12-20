import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Check if opponent is a copy of this strategy
        if len(set(opponent.history)) == 1 and opponent.history[0] == axelrod.Action.C:
            return axelrod.Action.C
        # If opponent's history is mostly cooperating, cooperate
        if sum(opponent.history) / len(opponent.history) > 0.5:
            return axelrod.Action.C
        # Otherwise, defect
        return axelrod.Action.D
