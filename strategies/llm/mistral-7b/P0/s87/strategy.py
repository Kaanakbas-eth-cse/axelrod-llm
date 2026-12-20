from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):

    def __init__(self, determinism=None):
        super().__init__(determinism=determinism)

    def strategy(self, opponent):
        cooperation = 1 - self._random.random()
        if len(self.history) > 0 and len(opponent.history) > 0:
            my_prev_action = self.history[-1]
            opp_prev_action = opponent.history[-1]

            if my_prev_action == Action.C and opp_prev_action == Action.D:
                cooperation = 0

        if cooperation >= 0.9:
            return Action.C
        else:
            return Action.D
