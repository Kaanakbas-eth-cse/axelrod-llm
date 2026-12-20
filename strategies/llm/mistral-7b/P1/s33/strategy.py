from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        self_history = [action for action, _ in self.history]
        opponent_history = [action for _, action in opponent.history]

        cooperative_moves = sum(1 for action in self_history if action == Action.C)
        cooperative_opponent_moves = sum(1 for action in opponent_history if action == Action.C)

        if cooperative_opponent_moves > len(opponent_history) - cooperative_opponent_moves:
            return Action.C

        if len(opponent_history) > 50 and cooperative_moves > len(self_history) - cooperative_moves:
            return Action.D

        return self._random.random() > 0.5 and self._random.random() < 1 - (1 / (len(self_history) + 1))
