from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        history = self.history + opponent.history
        cooperations = history.count(Action.C)
        total_actions = len(history)
        random_number = self._random.random()

        if total_actions == 0:
            return Action.C

        strategy = Action.C
        if total_actions >= 200:
            if cooperations / total_actions < 0.5:
                strategy = Action.D

        if random_number < 0.95:
            return strategy
        else:
            if random_number < 0.995:
                return Action.D if strategy == Action.C else Action.C
            else:
                if strategy == Action.C:
                    return Action.D
                else:
                    return Action.C
