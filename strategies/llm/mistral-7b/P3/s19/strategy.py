from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    name = "LLM Corrected"

    def strategy(self, opponent):
        history = self.history + opponent.history
        actions = [action for round_actions in history for action in round_actions]

        flipped_actions = [action if self._random.random() > 0.05 else (Action.C if action == Action.D else Action.D) for action in actions]
        cooperations = flipped_actions.count(Action.C)

        if len(history) < 200 or cooperations < 120:  # modify the threshold based on the actual number of rounds
            return Action.C if self._random.random() < 0.5 else Action.D
        else:
            if cooperations > len(history) - cooperations:  # majority of cooperations
                return Action.C
            else:
                return Action.D
