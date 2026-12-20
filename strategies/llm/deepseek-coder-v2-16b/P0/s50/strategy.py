import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If this is the first round, cooperate
        if not self.history:
            return axelrod.Action.C
        
        # Calculate the opponent's average cooperation ratio
        if len(opponent.history) == 0:
            # If opponent has not cooperated yet, assume cooperation
            opponent_coop_ratio = 1.0
        else:
            opponent_coop_ratio = sum(opponent.history) / len(opponent.history)
        
        # If the opponent has a higher cooperation ratio, cooperate, else defect
        if opponent_coop_ratio >= 0.5:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
