from axelrod import Player, Action
import random, math

class LLMStrategy(Player):
    def strategy(self, opponent):
        # Cooperate if the number of previous defections is less than the number of previous cooperations
        if sum(1 for action in self.history if action == Action.D) < sum(1 for action in self.history if action == Action.C):
            return Action.C
        else:
            return Action.D
