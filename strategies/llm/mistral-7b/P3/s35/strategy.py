from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    name = "LLM"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))

        if history_length == 0:
            return Action.C

        cooperative_moves = sum([1 for action in self.history[-history_length:] if action == Action.C])
        opponent_cooperative_moves = sum([1 for action in opponent.history[-history_length:] if action == Action.C])

        if cooperative_moves > opponent_cooperative_moves:
            return Action.D

        return Action.C
