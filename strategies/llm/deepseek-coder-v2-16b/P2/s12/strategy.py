import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate on the first move
        if random.random() < 0.55:  # 55% chance to cooperate, 45% chance to defect
            return axelrod.Action.C
        else:
            return axelrod.Action.D
