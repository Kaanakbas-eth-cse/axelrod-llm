from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        # Cooperate if the opponent cooperated more than 60% of the time
        # Defect otherwise or if the number of rounds is less than 120
        if len(self.history) < 120 or \
                sum(1 for action in opponent.history if action == Action.C) / len(opponent.history) > 0.6:
            return Action.C
        else:
            return Action.D
