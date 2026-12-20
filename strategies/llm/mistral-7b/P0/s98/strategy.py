from axelrod import Player, Action
import random, math

class LLMStrategy(Player):

    name = "TitForTat"
    version = "1.0"

    def strategy(self, opponent):
        my_history = self.history[0:200]
        if not my_history:
            return Action.C
        last_move = my_history[-1] if len(my_history) > 0 else None
        return last_move if last_move is not None else opponent.history[-1]
