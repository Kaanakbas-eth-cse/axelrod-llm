import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        
        opponent_defects = sum([1 for action in opponent.history if action == axelrod.Action.D])
        my_defects = sum([1 for action in self.history if action == axelrod.Action.D])

        if opponent_defects > len(opponent.history) / 2:  
            return axelrod.Action.D
        else:
            return axelrod.Action.C
