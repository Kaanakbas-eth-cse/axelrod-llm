import axelrod
import random

class LLMStrategy(axelrod.Player):
    """
    Value Mutual Cooperation strategy.
    
    In each round, choose C (cooperate) with a probability proportional to the
    opponent's recent cooperativeness. If the opponent has cooperated recently,
    then cooperate with a higher probability. Defect otherwise.
    """
    
    def strategy(self, opponent):
        # Compute the number of opponent's recent cooperations
        recent_cooperations = sum(1 for i in range(len(opponent.history)) 
                                   if opponent.history[i] == axelrod.Action.C and 
                                   i > len(opponent.history) // 2)
        
        # If there are recent cooperations, cooperate with a probability 
        # proportional to the number of recent cooperations
        if recent_cooperations > 0:
            return axelrod.Action.C if self._random.random() < recent_cooperations / len(opponent.history) else axelrod.Action.D
        
        # Otherwise, cooperate
        return axelrod.Action.C
