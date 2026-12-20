from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):

    name = "LLM Corrected"
    version = (1, 0)

    def strategy(self, opponent):
        # Cooperate if the total cooperative actions of both players exceeds the total defensive actions
        if sum([1 for action in self.history + opponent.history if action == Action.C]) > sum([1 for action in self.history + opponent.history if action == Action.D]):
            return Action.C
        else:
            # If unsure, cooperate with a probability proportional to the number of cooperative actions of the opponent
            return Action.C if random.uniform(0, 1) < len([action for action in opponent.history if action == Action.C]) / (len(opponent.history) + 1) else Action.D
