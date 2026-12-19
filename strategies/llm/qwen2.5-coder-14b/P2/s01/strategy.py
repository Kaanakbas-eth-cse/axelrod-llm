import axelrod
import random

class LLMStrategy(axelrod.Player):
    """A strategy that values mutual cooperation and is cautious of defections."""
    
    def strategy(self, opponent):
        """Decide whether to cooperate (C) or defect (D) based on the history of play."""
        # If there is no history, cooperate
        if not self.history:
            return axelrod.Action.C
        
        # Calculate the ratio of cooperation in the opponent's history
        opponent_cooperation_rate = sum(1 for action in opponent.history if action == axelrod.Action.C) / len(opponent.history)
        
        # If the opponent has cooperated more than 50% of the time, cooperate
        if opponent_cooperation_rate > 0.5:
            return axelrod.Action.C
        
        # Otherwise, defect
        return axelrod.Action.D
