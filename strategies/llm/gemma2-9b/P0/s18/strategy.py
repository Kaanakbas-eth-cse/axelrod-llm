from axelrod import Player, Action
import random

class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return Action.C
        if opponent.history[-1] == Action.C:
            return Action.C
        else:
            return Action.D
