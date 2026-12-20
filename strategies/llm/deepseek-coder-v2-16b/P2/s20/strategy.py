import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate on the first move
        if opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C  # Cooperate if the opponent cooperated last round
        else:
            return axelrod.Action.D  # Defect if the opponent defected last round
