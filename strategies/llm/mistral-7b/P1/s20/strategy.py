from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    name = "LLM Strategy"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        my_cooperative_moves = sum(1 for move in self.history[-history_length:] if move == Action.C)
        opponent_cooperative_moves = sum(1 for move in opponent.history[-history_length:] if move == Action.C)

        # Cooperate if we have cooperated more than our opponent in the recent past
        if my_cooperative_moves > opponent_cooperative_moves:
            return Action.C

        # Defect otherwise
        return Action.D
