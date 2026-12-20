from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        # Use self._random for randomness
        random_num = self._random.random()

        # Check the number of previous cooperative actions
        cooperative_actions = len([1 for action in self.history if action == Action.C])

        # If the opponent has cooperated more often than us, we cooperate
        if cooperative_actions < len([1 for action in opponent.history if action == Action.C]):
            return Action.C

        # If the opponent has defected more often than us, we defect
        if len([1 for action in opponent.history if action == Action.D]) > len([1 for action in self.history if action == Action.D]):
            return Action.D

        # If it's still not clear, we randomly decide
        if random_num > 0.5:
            return Action.C
        else:
            return Action.D
