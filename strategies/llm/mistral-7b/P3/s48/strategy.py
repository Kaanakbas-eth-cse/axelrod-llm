from __future__ import print_function
import random
import math
from axelrod.player import Creator, Action

class LLMStrategy(Creator):
    name = "LLM Strategy"
    version = [1, 0]

    def create_initial_strategy(self):
        return LLMStrategy()

class LLMStrategy(Action):
    def strategy(self, opponent):
        random_flip = self._random.random()

        # Prevent division by zero
        if random_flip + 0.000001 < 0.95:
            cooperation_ratio = sum(self.history) / (len(self.history) + 1)
            cooperation_ratio_opponent = sum(opponent.history) / len(opponent.history)
            if cooperation_ratio > cooperation_ratio_opponent:
                return Action.C

        # If cooperation_ratio is undefined (due to history being empty) or below the threshold, defect
        return Action.D if len(self.history) == 0 or cooperation_ratio < 0.55 else Action.C
