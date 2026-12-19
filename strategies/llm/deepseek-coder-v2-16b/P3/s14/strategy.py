import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history or 'D' not in opponent.history:
            return axelrod.Action.C  # Cooperate if opponent has not yet defected
        if 'D' in opponent.history:
            return axelrod.Action.D  # Defect if opponent has defected at least once
