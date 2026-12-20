from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):
    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        # The strategy chooses to cooperate if the opponent has cooperated more than it has defected, and defect otherwise
        opponent_coop = sum(1 for action in opponent.history if action == Action.C)
        my_coop = sum(1 for action in self.history if action == Action.C)
        if opponent_coop > my_coop:
            return Action.C
        else:
            return Action.D
