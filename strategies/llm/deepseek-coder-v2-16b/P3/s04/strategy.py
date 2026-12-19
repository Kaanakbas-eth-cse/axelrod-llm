import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'history'):
            self.history = []
        
        # If opponent has not played yet, cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # Count the number of times the opponent defected
        opponent_defects = sum(1 for action in opponent.history if action == axelrod.Action.D)
        
        # Calculate the probability of defecting based on the ratio of defected rounds by the opponent
        defect_probability = opponent_defects / len(opponent.history)
        
        # Flip a coin with a probability that the opponent will defect
        if self._random.random() < defect_probability:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
