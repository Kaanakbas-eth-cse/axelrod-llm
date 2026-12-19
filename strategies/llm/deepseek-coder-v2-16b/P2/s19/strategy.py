import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate on the first move
        
        # Calculate the proportion of cooperation in opponent's history
        cooperation_ratio = sum(action == axelrod.Action.C for action in opponent.history) / len(opponent.history) if opponent.history else 0
        
        # If the opponent has cooperated more than 50% of the time, cooperate
        if cooperation_ratio >= 0.5:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
