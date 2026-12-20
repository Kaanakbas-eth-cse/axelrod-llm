from axelrod import Player, Action
import random

class LLMStrategy(Player):
    name = "LLM Strategy"

    def strategy(self, opponent):
        history = self.history + opponent.history
        num_cooperations = sum(1 for action in history if action == Action.C)

        if len(history) < 200:
            return Action.C

        if num_cooperations > len(history) * 0.8:
            return Action.C

        if random.random() < 0.05:
            return Action.D
        else:
            return Action.C
