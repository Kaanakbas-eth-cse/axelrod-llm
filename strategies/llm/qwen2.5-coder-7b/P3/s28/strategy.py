import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axl.Action.C  # Always cooperate on the first move
        
        # Calculate the proportion of the opponent's history that is cooperation
        cooperate_rate = opponent.cooperations / len(opponent.history)
        
        # Use a logistic function to adjust the probability of cooperation
        # The logistic function is symmetric around 0.5 with a sharp transition
        p_c = 1 / (1 + math.exp(-10 * (cooperate_rate - 0.5)))
        
        # Introduce a small noise to avoid predictable behavior
        noise = self._random.random() < 0.05
        
        if noise:
            # If noisy, flip a coin with equal probability to cooperate or defect
            return axl.Action.C if self._random.random() < 0.5 else axl.Action.D
        
        # Otherwise, choose action based on the adjusted probability
        return axl.Action.C if self._random.random() < p_c else axl.Action.D
