from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        actions = [action for action in history if action is Action.C or action is Action.D]
        cooperations = sum(1 for action in actions if action is Action.C)

        # Cooperate more than 60% of the time
        if len(actions) > 0 and cooperations > math.ceil(0.6 * len(actions)):
            return Action.C

        # Otherwise, defect
        return Action.D
