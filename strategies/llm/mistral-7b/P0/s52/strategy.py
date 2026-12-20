from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        if history_length == 0:
            return Action.C

        self_actions = [action for action in self.history[-history_length:] if action is not None]
        opp_actions = [action for action in opponent.history[-history_length:] if action is not None]

        # Count the number of cooperations by both players
        mutual_cooperations = sum(1 for a, b in zip(self_actions, opp_actions) if a == b == Action.C)

        # Compute the proportion of cooperations by both players
        cooperation_ratio = mutual_cooperations / history_length

        # Choose action based on the cooperation ratio and a random factor
        if cooperation_ratio >= 0.9:
            return Action.C
        elif cooperation_ratio < 0.9 and self._random.random() < 0.1:
            return Action.D
        else:
            return self._random_action()

    def _random_action(self):
        return Action.C if self._random.random() < 0.5 else Action.D
