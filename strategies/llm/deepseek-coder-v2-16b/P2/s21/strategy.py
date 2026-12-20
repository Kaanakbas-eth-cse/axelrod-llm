import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent's history is empty, choose C (cooperate)
        if not opponent.history:
            return axelrod.Action.C
        # If the last action of the opponent was D (defect), choose D (defect)
        if opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        # Otherwise, choose C (cooperate)
        return axelrod.Action.C
