from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return Action.C
        else:
            return Action(opponent.history[-1])
