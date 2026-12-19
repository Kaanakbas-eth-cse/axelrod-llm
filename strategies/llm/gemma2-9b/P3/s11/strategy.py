import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_history = self.history
        opp_history = opponent.history

        if len(my_history) == 0 or len(opp_history) == 0:
            return axelrod.Action.C  
        
        coop_count = sum(1 for act in opp_history if act == axelrod.Action.C)
        
        return axelrod.Action.C if coop_count / len(opp_history) > 0.8 else axelrod.Action.D
