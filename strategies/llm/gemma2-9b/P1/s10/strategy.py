import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return axelrod.Action.C
        
        cooperation_count = sum(1 for action in self.history if action == axelrod.Action.C)
        opponent_cooperation_count = sum(1 for action in opponent.history if action == axelrod.Action.C)
        
        if cooperation_count > len(self.history) / 2 and opponent_cooperation_count > len(opponent.history) / 2:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
