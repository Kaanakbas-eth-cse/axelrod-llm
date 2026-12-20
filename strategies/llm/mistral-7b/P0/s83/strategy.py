from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        coop_count = sum(1 for action in history if action == Action.C)

        if coop_count <= len(history) // 2:
            return Action.D
        else:
            return Action.C
