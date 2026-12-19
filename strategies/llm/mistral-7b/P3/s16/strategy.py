from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        actions = [action for round_history in history for action in round_history]
        cooperations = actions.count(Action.C)
        total_actions = len(actions)
        randomness = self._random.random()

        if cooperations / total_actions > 0.7:
            return Action.C
        if total_actions - cooperations <= 1 and randomness > 0.5:
            return Action.C
        return Action.D
