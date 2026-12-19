import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        if opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        else:
            if self._random.random() < 0.9:  # 90% chance of retaliation
                return axelrod.Action.D
            else:  # 10% chance to forgive
                return axelrod.Action.C
