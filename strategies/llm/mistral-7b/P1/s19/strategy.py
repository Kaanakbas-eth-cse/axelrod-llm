from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    name = "LLMCorrected"

    def strategy(self, opponent):
        opponent_history = opponent.history[0] if len(opponent.history) > 0 else []
        own_history = self.history[0] if len(self.history) > 0 else []

        num_matches = len(own_history) if len(own_history) > len(opponent_history) else len(opponent_history)
        same_strategy = all(own[0] == opponent[0] for own, opponent in zip(own_history[-num_matches:], opponent_history[-num_matches:]))

        if same_strategy:
            if num_matches >= 10:
                return Action.C
            elif random.random() < 0.3:
                return Action.C
            else:
                return Action.D
        elif random.random() < 0.3:
            return Action.C
        else:
            return Action.D
