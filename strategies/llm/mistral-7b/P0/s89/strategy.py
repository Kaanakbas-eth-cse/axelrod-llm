from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    def strategy(self, opponent):
        # Cooperate if more than 60% of my past moves and the opponent's past moves were cooperative.
        my_cooperation, opponent_cooperation = sum(1 for action in self.history if action == Action.C) / len(self.history), sum(1 for action in opponent.history if action == Action.C) / len(opponent.history)
        if my_cooperation > 0.6 and opponent_cooperation > 0.6:
            return Action.C
        # Otherwise, defect.
        return Action.D
