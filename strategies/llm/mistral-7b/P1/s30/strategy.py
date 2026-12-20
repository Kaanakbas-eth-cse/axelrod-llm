from axelrod import Player, Action
import random

class LLMStrategy(Player):
    name = "tit-for-tat"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        if not history:
            return Action.C

        last_move = history[-1] if history else None
        if last_move == Action.C:
            return last_move
        elif last_move == Action.D:
            return Action.D if self._random.random() > 0.5 else Action.C
