from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):
    name = 'LLM'

    def strategy(self, opponent):
        if not opponent.history or len(opponent.history) <= 1:
            return Action.C

        # Count the number of C actions by self and opponent
        self_C_count, opp_C_count = sum(1 for action in self.history if action == Action.C), sum(1 for action in opponent.history if action == Action.C)

        # If both have chosen C equally often, cooperate
        if math.isclose(self_C_count, opp_C_count, rel_tol=0.01):
            return Action.C

        # If opponent has cooperated more, defect
        if opp_C_count > self_C_count:
            return Action.D

        # Otherwise, cooperate
        return Action.C
