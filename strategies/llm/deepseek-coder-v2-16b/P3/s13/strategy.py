import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has cooperated at least once, cooperate with probability 0.95, otherwise defect
        if opponent.history.count('C') > 0:
            return 'C' if self._random.random() > 0.05 else 'D'
        else:
            return 'D'
