import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If this is the first round, cooperate
        if not self.history:
            return axelrod.Action.C
        
        # Calculate the probability of cooperating based on the opponent's history
        cooperate_prob = 0.9  # Example probability, you can adjust this based on your strategy
        
        # Randomly decide to cooperate or defect based on the calculated probability
        if self._random.random() < cooperate_prob:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
