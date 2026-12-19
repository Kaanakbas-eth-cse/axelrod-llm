import axelrod
import random
import math

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Check if the strategy should cooperate based on the probability of flipping a mistake
        if self._random.random() < 0.05:
            return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D
        
        # If no mistake, follow a tit-for-tat strategy
        if not self.history:
            return axelrod.Action.C
        if opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
