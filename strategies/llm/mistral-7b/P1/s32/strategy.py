from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM Corrected"

    def strategy(self, opponent):
        history_len = min(len(self.history), len(opponent.history))

        if history_len < 100:
            return self._random_action()

        # Calculate the ratio of cooperation over the last 100 rounds
        cooperation_ratio = sum([1 if act == Action.C else 0 for act in self.history[-100:]] +
                                [1 if act == Action.C else 0 for act in opponent.history[-100:]]) / 200

        # Randomly choose cooperation or defection based on the cooperation ratio
        return Action.C if cooperation_ratio > 0.6 else self._random_action()

    def _random_action(self):
        return Action.C if self._random.random() < 0.6 else Action.D
