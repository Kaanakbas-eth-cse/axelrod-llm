import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return axelrod.Action.C
        my_last_action = self.history[-1]
        opponent_last_action = opponent.history[-1]
        if opponent_last_action == axelrod.Action.C and my_last_action == axelrod.Action.C:
            return axelrod.Action.C
        elif opponent_last_action == axelrod.Action.D and my_last_action == axelrod.Action.D:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
