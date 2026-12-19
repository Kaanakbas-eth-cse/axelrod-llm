import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        # Simple Tit for Tat strategy with a probabilistic mutation
        if opponent.history[-1] == axelrod.Action.C:
            if random.random() < 0.85:  # 85% chance to cooperate if opponent cooperated
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:
            if random.random() < 0.15:  # 15% chance to defect if opponent defected
                return axelrod.Action.C
            else:
                return axelrod.Action.D
