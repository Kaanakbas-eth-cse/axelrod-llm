import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Initialize a probability threshold
        threshold = 0.9
        
        # Check if the opponent is a copy of the current player
        if opponent.__class__ == self.__class__:
            # Use a fixed strategy for cooperation
            return axelrod.Action.C
        else:
            # Calculate the probability of error for each action
            error_prob = 0.05
            flip_prob = self._random.random()
            
            # Determine the action based on the flip probability and error probability
            if flip_prob < error_prob:
                # Flip the action with a probability of 0.05
                if self.history[-1] == axelrod.Action.C:
                    return axelrod.Action.D
                else:
                    return axelrod.Action.C
            else:
                # Use a fixed strategy based on the opponent's history
                opponent_defect_count = sum(1 for action in opponent.history if action == axelrod.Action.D)
                if opponent_defect_count / len(opponent.history) > threshold:
                    return axelrod.Action.D
                else:
                    return axelrod.Action.C
