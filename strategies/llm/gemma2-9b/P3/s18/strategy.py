import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C
        last_action = opponent.history[-1]
        if last_action == axelrod.Action.C:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
