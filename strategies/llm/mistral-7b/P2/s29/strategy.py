from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        self_history = self.history[1:] if self.history else []
        opponent_history = opponent.history[1:] if opponent.history else []

        def punishment_threshold(n):
            return math.ceil(n * 0.3)

        punishment_threshold_length = punishment_threshold(len(self_history) + len(opponent_history))

        mutual_cooperation = any(x == y == Action.C for x, y in zip(self_history[-punishment_threshold_length:], opponent_history[-punishment_threshold_length:]))

        if mutual_cooperation:
            return Action.C
        else:
            return Action.D
