import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Start with cooperation
        if opponent.history[-1] == axelrod.Action.C:
            if random.random() < 0.8:  # 80% chance to cooperate if opponent cooperated
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:
            if random.random() < 0.2:  # 20% chance to cooperate if opponent defected
                return axelrod.Action.C
            else:
                return axelrod.Action.D
