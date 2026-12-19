import axelrod
import random
import math

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Initialize the probability of cooperation
        prob_coop = 0.5
        
        # If there is history, update the probability based on the opponent's actions
        if len(opponent.history) > 0:
            # Calculate the number of times the opponent has defected in the past
            num_defects = sum(1 for action in opponent.history if action == axelrod.Action.D)
            num_coop = len(opponent.history) - num_defects
            
            # Calculate the probability of cooperation based on the ratio of cooperation to total actions
            if num_defects + num_coop > 0:
                prob_coop = num_coop / (num_defects + num_coop)
            
            # Add a small noise to the probability to account for the 0.05 chance of a mistake
            prob_coop += 0.025 * (2 * self._random.random() - 1)  # Adding noise within a range of -0.025 to 0.025
        
        # Decide to cooperate or defect based on the updated probability
        if self._random.random() < prob_coop:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
