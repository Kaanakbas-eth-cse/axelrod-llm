from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def __init__(self, _=None):
        super().__init__()

    def strategy(self, opponent):
        history = self.history + opponent.history
        flipped_prob = 0.05
        total_actions = len(history)
        cooperation = total_actions - history.count(Action.D)
        random_flip = self._random.random()

        if cooperation / total_actions > 0.6:
            # Cooperate if more than 60% of actions have been cooperative
            return Action.C
        elif cooperation / total_actions < 0.4:
            # Defect if less than 40% of actions have been cooperative
            return Action.D
        else:
            # Randomly choose between cooperating and defecting when in doubt
            if random_flip < flipped_prob:
                return Action.D
            else:
                return Action.C
