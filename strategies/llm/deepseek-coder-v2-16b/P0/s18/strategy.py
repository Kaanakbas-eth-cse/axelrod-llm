import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        if len(self.history) >= 1 and self.history[-1] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D  # Defect if opponent defected last round
        if self._random.random() < 0.5:  # Randomly choose between cooperate and defect
            return axelrod.Action.C
        else:
            return axelrod.Action.D
