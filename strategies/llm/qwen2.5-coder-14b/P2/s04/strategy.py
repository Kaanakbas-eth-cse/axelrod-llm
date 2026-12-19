import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Cooperate initially
        if not self.history:
            return axelrod.Action.C
        
        # Calculate the frequency of cooperation in the opponent's history
        opponent_cooperation_rate = opponent.history.count(axelrod.Action.C) / len(opponent.history)
        
        # Cooperate if the opponent has cooperated more than 50% of the time
        if opponent_cooperation_rate > 0.5:
            return axelrod.Action.C
        
        # Otherwise, defect
        return axelrod.Action.D
