from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):
    name = "LLM"
    version = [2, 0]

    def strategy(self, opponent):
        # Cooperate with probability 0.55, and defect with probability 0.45
        # with the remaining 0.05 probability, the action is randomly flipped
        cooperate_prob = 0.55
        flip_prob = 0.05

        cooperate = self._random.random() < cooperate_prob

        # With a 0.05 probability, the action is flipped
        if self._random.random() < flip_prob:
            cooperate = not cooperate

        return Action.C if cooperate else Action.D
