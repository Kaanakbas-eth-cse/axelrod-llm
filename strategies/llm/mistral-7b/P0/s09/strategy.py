from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "Random Cooperator"
    version = "1.0"

    def strategy(self, opponent):
        # Choose to cooperate with a probability of 0.8
        probability = 0.8
        if self._random.random() < probability:
            return Action.C
        else:
            return Action.D
