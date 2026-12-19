import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Initialize the probability of cooperation
        p_cooperate = 0.5
        
        # Update the probability based on the opponent's history
        if opponent.history:
            if opponent.history[-1] == axelrod.Action.C:
                p_cooperate += 0.05
            else:
                p_cooperate -= 0.05
        
        # Apply the probability with a small chance of flipping the decision
        if self._random.random() < p_cooperate:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
