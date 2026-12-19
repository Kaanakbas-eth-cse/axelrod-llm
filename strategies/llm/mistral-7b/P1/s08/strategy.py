from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def strategy(self, opponent):
        history = self.history + opponent.history
        if len(history) > 200:
            history = history[-200:]
        cooperation_count = sum(1 for action in history if action == Action.C)
        if cooperation_count > 100:
            return Action.D
        return Action.C
