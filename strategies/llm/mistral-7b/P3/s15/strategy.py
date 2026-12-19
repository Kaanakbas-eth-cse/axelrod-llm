from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    name = 'LLM Strategy'
    version = '1.0'

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))

        if history_length < 200:
            return self.random_action()

        cooperative_moves = sum(1 for action in zip(self.history[-200:], opponent.history[-200:]) if action[0] == Action.C and action[1] == Action.C)
        cooperative_ratio = cooperative_moves / history_length

        if cooperative_ratio > 0.7:
            return Action.C

        return self.random_action()

    def random_action(self):
        return Action(self._random.random() < 0.5)
