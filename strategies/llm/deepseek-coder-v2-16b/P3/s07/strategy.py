import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent's history is empty, default to cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # Calculate the probability of making a mistake
        mistake_probability = 0.05
        
        # Flip a coin to decide if the action should be flipped
        if self._random.random() < mistake_probability:
            # If the coin flip is heads, the action should be flipped
            if opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.D
            else:
                return axelrod.Action.C
        else:
            # If the coin flip is tails, the action remains the same
            return opponent.history[-1]
