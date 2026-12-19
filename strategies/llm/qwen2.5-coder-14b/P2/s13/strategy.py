import random
import axelrod

class LLMStrategy(axelrod.Player):
    """A strategy that values mutual cooperation and adapts to the opponent's behavior."""
    
    def strategy(self, opponent):
        # Start by cooperating
        if not opponent.history:
            return axelrod.Action.C
        
        # Calculate the ratio of cooperation to defection in the opponent's history
        cooperation_count = opponent.history.count(axelrod.Action.C)
        defection_count = len(opponent.history) - cooperation_count
        cooperation_ratio = cooperation_count / len(opponent.history)
        
        # If the opponent has cooperated more than 50% of the time, continue to cooperate
        if cooperation_ratio > 0.5:
            return axelrod.Action.C
        
        # Otherwise, defect with a higher probability
        if self._random.random() < 0.7:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
