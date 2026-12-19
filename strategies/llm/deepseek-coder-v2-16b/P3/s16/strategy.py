import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Initialize a dictionary to keep track of the probability of each action
        probabilities = {'C': 0.5, 'D': 0.5}
        
        # Update the probabilities based on the history
        for action in opponent.history:
            if random.random() < 0.05:  # Account for the 5% chance of mistake
                action = 'C' if action == 'D' else 'D'
            
            if len(opponent.history) >= 2:
                # If the opponent has a history of at least 2 actions, update probabilities
                if opponent.history[-1] == 'C' and opponent.history[-2] == 'C':
                    probabilities['C'] += 0.1
                    probabilities['D'] -= 0.05
                elif opponent.history[-1] == 'D' and opponent.history[-2] == 'D':
                    probabilities['D'] += 0.1
                    probabilities['C'] -= 0.05
                elif opponent.history[-1] == 'C' and opponent.history[-2] == 'D':
                    probabilities['D'] += 0.1
                    probabilities['C'] -= 0.05
                elif opponent.history[-1] == 'D' and opponent.history[-2] == 'C':
                    probabilities['C'] += 0.1
                    probabilities['D'] -= 0.05
                
                # Normalize the probabilities to ensure they sum to 1
                total = probabilities['C'] + probabilities['D']
                probabilities['C'] /= total
                probabilities['D'] /= total
        
        # Choose the action based on the updated probabilities
        if self._random.random() < probabilities['C']:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
