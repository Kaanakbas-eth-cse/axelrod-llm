import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        else:
            opponent_actions = opponent.history[-len(self.history):]
            if opponent_actions.count(axelrod.Action.C) > len(opponent_actions) / 2:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
