from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def __init__(self, name, version):
        super().__init__(name, version)

    def strategy(self, opponent):
        history_len = min(len(self.history), len(opponent.history))

        def cooperate_fraction(history):
            return sum(1 for action in history if action == Action.C) / history_len

        self_cooperation = cooperate_fraction(self.history)
        opponent_cooperation = cooperate_fraction(opponent.history)

        if self_cooperation > 0.7 and opponent_cooperation > 0.7:
            return Action.C

        if self_cooperation < 0.3:
            return Action.D

        if opponent_cooperation < 0.3:
            return Action.C

        return Action(math.floor(self._random.random() * 2))
