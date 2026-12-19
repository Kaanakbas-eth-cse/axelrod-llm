from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    name = "TitForTat"
    version = "1.0"

    def strategy(self, opponent):
        self.previous_action = None

        def tft_move(opponent_history):
            if opponent_history and self.previous_action:
                return self.previous_action if self.previous_action == opponent_history[-1] else Action.C
            return Action.C

        return tft_move(opponent.history if opponent.history else [])
