import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has defected more than once, use TitForTat
        if len(opponent.history) > 0 and opponent.history.count('D') > 1:
            if len(self.history) == 0 or self.history[-1] == 'C':
                return axelrod.Action.D
        # Otherwise, cooperate
        return axelrod.Action.C
