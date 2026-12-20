import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Initialize a dictionary to store the cumulative scores for each action
        cumulative_scores = {'C': 0, 'D': 0}
        
        # Iterate over the history to calculate cumulative scores
        for i in range(len(self.history)):
            if self.history[i] == 'C' and opponent.history[i] == 'C':
                cumulative_scores['C'] += 3
                cumulative_scores['D'] += 3
            elif self.history[i] == 'C' and opponent.history[i] == 'D':
                cumulative_scores['C'] += 0
                cumulative_scores['D'] += 5
            elif self.history[i] == 'D' and opponent.history[i] == 'C':
                cumulative_scores['C'] += 5
                cumulative_scores['D'] += 0
            elif self.history[i] == 'D' and opponent.history[i] == 'D':
                cumulative_scores['C'] += 1
                cumulative_scores['D'] += 1
        
        # Choose the action based on the cumulative scores
        if cumulative_scores['C'] >= cumulative_scores['D']:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
