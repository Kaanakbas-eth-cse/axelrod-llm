import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return axelrod.Action.C  # Cooperate in the first round
        if self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C  # Cooperate if opponent cooperated last round
        if self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D  # Defect if opponent defected last round
        if self._random.random() < 0.1:  # 10% chance to defect
            return axelrod.Action.D
        return axelrod.Action.C  # Otherwise, cooperate
