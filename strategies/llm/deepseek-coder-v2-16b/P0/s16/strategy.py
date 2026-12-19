import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        elif len(opponent.history) == 0:
            return axelrod.Action.D  # Defect on the first move if opponent is a copy
        elif opponent.history[-1] == axelrod.Action.C:
            if self._random.random() < 0.9:  # 90% chance to cooperate if opponent cooperates
                return axelrod.Action.C
            else:
                return axelrod.Action.D  # 10% chance to defect if opponent cooperates
        else:
            if self._random.random() < 0.1:  # 10% chance to defect if opponent defects
                return axelrod.Action.D
            else:
                return axelrod.Action.C  # 90% chance to cooperate if opponent defects
