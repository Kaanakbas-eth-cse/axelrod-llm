from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        self_history = set(self.history[-200:])
        opponent_history = set(opponent.history[-200:])

        cooperation_count = len(self_history & opponent_history)

        if cooperation_count >= 190:
            return Action.D
        elif cooperation_count >= 150:
            return Action.C if random.random() < 0.5 else Action.D
        else:
            return Action.D
