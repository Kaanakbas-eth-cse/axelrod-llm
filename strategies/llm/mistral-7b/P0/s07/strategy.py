from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):
    name = "RandomCooperator"
    version = (1, "Initial Release")

    def strategy(self, opponent):
        # Cooperate with a probability of 0.8
        cooperate_prob = 0.8
        if self._random.random() < cooperate_prob:
            return Action.C
        else:
            return Action.D
