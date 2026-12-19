import axelrod
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.name = "LLMStrategy"

    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        if opponent.history[-1] == axelrod.Action.C:
            if random.random() < 0.98:  # 98% chance to cooperate
                return axelrod.Action.C
            else:
                return axelrod.Action.D  # 2% chance to defect
        else:
            if random.random() < 0.02:  # 2% chance to forgive
                return axelrod.Action.C
            else:
                return axelrod.Action.D  # 98% chance to defect
