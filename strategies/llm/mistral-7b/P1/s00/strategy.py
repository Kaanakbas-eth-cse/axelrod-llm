from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        # Cooperate if the opponent cooperated more than defected so far
        # Defect otherwise
        opponent_score = sum(1 if act == Action.D else 0 for act in opponent.history[-200:])
        my_score = sum(1 if act == Action.C else 0 for act in self.history[-200:])
        return Action.C if my_score > opponent_score else Action.D
