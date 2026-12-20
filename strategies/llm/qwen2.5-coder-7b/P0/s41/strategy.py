import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C  # Start with cooperation
        
        # Calculate the number of times the opponent has cooperated and defected
        num_opponent_cooperate = opponent.history.count(axl.Action.C)
        num_opponent_defect = opponent.history.count(axl.Action.D)
        
        # Calculate the probability of cooperation based on opponent's history
        if num_opponent_cooperate + num_opponent_defect == 0:
            cooperate_prob = 0.5
        else:
            cooperate_prob = num_opponent_cooperate / (num_opponent_cooperate + num_opponent_defect)
        
        # Use a random number generator to decide whether to cooperate or defect
        if self._random.random() < cooperate_prob:
            return axl.Action.C
        else:
            return axl.Action.D
