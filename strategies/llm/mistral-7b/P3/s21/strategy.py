from axelrod import Action, Player
import math, random

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        cooperation = history.count(Action.C)
        random_actions = history.count(Action.D) + \
            math.ceil(len(history) * 0.05)

        if cooperation >= len(history) - random_actions:
            return Action.C
        else:
            return Action.D
