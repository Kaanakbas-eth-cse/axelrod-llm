import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        if random.random() < 0.05:
            return axelrod.Action.D  # Flip action with a 5% chance
        if 'D' in opponent.history:
            return axelrod.Action.D  # Defect if opponent has defected before
        return axelrod.Action.C  # Cooperate otherwise
