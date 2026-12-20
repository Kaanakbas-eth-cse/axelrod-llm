from __future__ import print_function
import random, collections
from axelrod import Player, Action

class LLMStrategy(Player):
    """ Lloyd-Satic's tit-for-tat strategy in the iterated prisoner's dilemma game."""

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        """ Choose action based on history of actions by self and opponent. """
        self_history = collections.deque(self.history, 200)
        opponent_history = collections.deque(opponent.history, 200)

        # Cooperate initially and then mimic opponent's last action
        if len(self_history) < 2:
            return Action.C
        else:
            return self_history[-1] if self_history[-1] == opponent_history[-1] else Action.D
