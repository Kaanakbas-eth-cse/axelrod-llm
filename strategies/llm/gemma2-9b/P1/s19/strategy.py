import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return axelrod.Action.C  
        
        coop_count = sum(1 for action in self.history if action == axelrod.Action.C)
        defect_count = sum(1 for action in self.history if action == axelrod.Action.D)

        opponent_coop_count = sum(1 for action in opponent.history if action == axelrod.Action.C)
        opponent_defect_count = sum(1 for action in opponent.history if action == axelrod.Action.D)

        if coop_count > defect_count and opponent_coop_count > opponent_defect_count:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
