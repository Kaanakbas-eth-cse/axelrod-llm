from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    def strategy(self, opponent):
        self._history = self._history or []
        self._history.append((self.action, opponent.action))

        cooperation_probability = 0.5
        if len(self._history) < 50:
            cooperation_probability = 1.0

        if random.uniform(0, 1) < cooperation_probability:
            return Action.C
        else:
            return Action.D
