from axelrod import Player, Action
import random

class LLMStrategy(Player):
    name = "LLM"

    def strategy(self, opponent):
        history = self.history + opponent.history
        cooperate_count = history.count(Action.C)
        if cooperate_count > len(history) // 2:
            return Action.C
        else:
            return Action.D
