import axelrod
import random
import math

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
        
        # Calculate the probability of cooperating based on cumulative scores
        prob_cooperate = 0.5  # Start with a baseline probability
        if cumulative_scores['C'] > cumulative_scores['D']:
            prob_cooperate += 0.1  # Increase the probability if cumulative score favors cooperation
        elif cumulative_scores['C'] < cumulative_scores['D']:
            prob_cooperate -= 0.1  # Decrease the probability if cumulative score favors defection
        
        # Add some noise to the probability
        prob_cooperate += (self._random.random() - 0.5) * 0.2
        prob_cooperate = max(0, min(1, prob_cooperate))
        
        # Make a decision based on the calculated probability
        if self._random.random() < prob_cooperate:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
