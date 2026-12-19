from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM Corrected"
    version = (1, "corrected")

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history), 200)
        if history_length == 0:
            return Action.C

        cooperations = sum([1 for action in self.history[-history_length:] if action == Action.C])
        opponents_cooperations = sum([1 for action in opponent.history[-history_length:] if action == Action.C])

        if cooperations == opponents_cooperations == history_length:
            return Action.C
        elif cooperations > opponents_cooperations:
            return Action.C if self._random.random() > 0.5 else Action.D
        else:
            return Action.D if self._random.random() > 0.5 else Action.C
