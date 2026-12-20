from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        num_cooperations = sum(1 for action in history if action == Action.C)
        num_players = len(history) * 2

        if num_cooperations / num_players >= 0.95:
            return Action.C
        else:
            return Action.D
