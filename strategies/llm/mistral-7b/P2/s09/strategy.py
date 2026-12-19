from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        if not self.history or len(self.history) < 3:
            return Action.C

        cooperative_ratio = sum(1 for round_action in self.history[-3:] if round_action == Action.C) / 3

        if cooperative_ratio > 0.6:
            return Action.C
        elif cooperative_ratio > 0.3:
            if opponent.history and len(opponent.history) > 0 and opponent.history[-1] == Action.C:
                return Action.C
        else:
            return Action.D
