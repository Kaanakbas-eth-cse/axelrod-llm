from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):
    name = "LLM Corrected"

    def strategy(self, opponent):
        history_len = min(len(self.history), len(opponent.history))

        def average(seq):
            return sum(seq) / len(seq) if seq else 0

        if not history_len:
            return Action.C

        self_averages = average([a.action for a in self.history[-history_len:]])
        opponent_averages = average([a.action for a in opponent.history[-history_len:]])

        if self_averages > 0.6 and opponent_averages > 0.6:
            return Action.C
        elif self_averages > 0.6:
            return Action.D
        elif opponent_averages > 0.6:
            return Action.C
        else:
            return Action.D if self._random.random() > 0.5 else Action.C
