from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        last_move = self.history[-1] if self.history else None
        if last_move is None or last_move == Action.C:
            return Action.C
        else:
            return Action.D
