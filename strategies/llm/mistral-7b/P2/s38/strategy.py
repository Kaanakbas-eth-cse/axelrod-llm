from axelrod import Action, Player
import random

class LLMStrategy(Player):
    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        cooperation_moves = sum(1 for move in history if move == Action.C)
        num_rounds = len(history)

        if num_rounds < 200:
            return Action.C

        if cooperation_moves / num_rounds > 0.6:
            return Action.C
        else:
            return Action.D
