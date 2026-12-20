import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        """
        Choose C (cooperate) with a high probability if the opponent has
        cooperated in the previous round, and D (defect) otherwise.
        """
        if len(opponent.history) > 1 and opponent.history[-1] == axelrod.Action.C:
            # Cooperate if opponent cooperated last round
            return axelrod.Action.C
        else:
            # Defect otherwise
            return axelrod.Action.D
