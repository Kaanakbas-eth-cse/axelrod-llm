from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return Action.C
        else:
            return Action(opponent.history[-1])
