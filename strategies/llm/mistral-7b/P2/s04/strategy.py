from axelrod import Player, Action
import random

class LLMStrategy(Player):
    name = "LLM Corrected"
    version = "1.0"

    def strategy(self, opponent):
        # Cooperate if the current round is less than 20% of the game length or
        # if the history shows more cooperative actions than defection actions
        game_length = len(self.history)
        if game_length < int(0.2 * game_length) or \
                sum(1 for action in self.history if action == Action.C) > \
                sum(1 for action in self.history if action == Action.D):
            return Action.C
        else:
            return Action.D
