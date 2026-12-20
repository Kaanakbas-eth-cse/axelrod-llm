from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def strategy(self, opponent):
        if self._num_rounds <= 200:
            self._num_rounds += 1

        cooperation_frequency = (sum([1 for action in self.history[-200:] if action == Action.C]) +
                                 sum([1 for action in opponent.history[-200:] if action == Action.C])) / 400

        if cooperation_frequency > 0.6:
            return Action.C

        return Action.D
