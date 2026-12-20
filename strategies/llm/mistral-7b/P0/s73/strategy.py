from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    def strategy(self, opponent):
        # Cooperate if the opponent has cooperated more often than defected
        if sum(1 for action in opponent.history if action == Action.C) > sum(1 for action in opponent.history if action == Action.D):
            return Action.C
        else:
            # Otherwise, defect
            return Action.D
