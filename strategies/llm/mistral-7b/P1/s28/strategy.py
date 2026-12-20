from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM_strategy"
    version = "1.0"

    def strategy(self, opponent):
        self.score = 0
        for action in opponent.history[-200:]:
            if action == Action.C:
                self.score += 3
            elif action == Action.D:
                self.score += (5 if self.previous_action() == Action.D else 0)
        if math.isnan(self.score) or self.score < 0:
            self.score = 0
        if random.random() < math.exp(self.score - 200) / math.exp(200):
            return Action.D
        else:
            return Action.C

    def previous_action(self):
        if not self.history:
            return Action.C
        return self.history[-1]
