import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent's history is empty, default to cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # If the opponent's last action was defect, defect
        if opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        
        # Otherwise, cooperate
        return axelrod.Action.C
