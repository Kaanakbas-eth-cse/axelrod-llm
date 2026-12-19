import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Initialize a dictionary to store the cumulative scores for each action
        cumulative_scores = {'C': 0, 'D': 0}
        
        # Calculate the cumulative scores for the opponent's actions
        for i in range(len(self.history)):
            if self.history[i] == 'C' and opponent.history[i] == 'C':
                cumulative_scores['C'] += 3
                cumulative_scores['D'] += 0
            elif self.history[i] == 'C' and opponent.history[i] == 'D':
                cumulative_scores['C'] += 0
                cumulative_scores['D'] += 5
            elif self.history[i] == 'D' and opponent.history[i] == 'C':
                cumulative_scores['C'] += 5
                cumulative_scores['D'] += 0
            elif self.history[i] == 'D' and opponent.history[i] == 'D':
                cumulative_scores['C'] += 1
                cumulative_scores['D'] += 1
        
        # Calculate the probability of choosing each action based on cumulative scores
        prob_cooperate = 1 / (1 + math.exp(len(self.history) - 0.5))
        prob_defect = 1 - prob_cooperate
        
        # Flip a coin with a probability of 0.05 to decide the action
        if self._random.random() < 0.95:
            if cumulative_scores['C'] > cumulative_scores['D']:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:
            if cumulative_scores['C'] < cumulative_scores['D']:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
