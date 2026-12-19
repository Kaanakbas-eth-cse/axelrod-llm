import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        if len(opponent.history) < 10:
            return axelrod.Action.C
        if opponent.cooperations > opponent.defections:
            return axelrod.Action.C
        return axelrod.Action.D
