from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    name = "LLM"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        if history_length < 200:
            return self.random_strategy(opponent)

        cooperative_moves = self.count_cooperative_moves(opponent)
        if cooperative_moves > 150:
            return Action.C

        return self.random_strategy(opponent)

    def count_cooperative_moves(self, opponent):
        count = 0
        for i in range(min(len(self.history), len(opponent.history))):
            if self.history[i] == opponent.history[i] == Action.C:
                count += 1
        return count

    def random_strategy(self, opponent):
        if self.random_bool():
            return Action.C
        return Action.D

    def random_bool(self):
        return self._random.random() < 0.5
