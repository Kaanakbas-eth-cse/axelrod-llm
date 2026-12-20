from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        # Cooperate if the opponent has cooperated more than defected in the past
        if sum(1 for action in opponent.history if action == Action.C) > sum(1 for action in opponent.history if action == Action.D):
            return Action.C
        else:
            # Otherwise, defect
            return Action.D
