import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        if len(self.history) == 1:
            return axelrod.Action.C
        if opponent.history[-1] == axelrod.Action.C:
            if random.random() < 0.9:  # 90% chance of cooperating if opponent cooperated
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:  # opponent defected
            if random.random() < 0.1:  # 10% chance of cooperating after opponent defected
                return axelrod.Action.C
            else:
                return axelrod.Action.D
