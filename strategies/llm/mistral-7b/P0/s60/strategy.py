from axelrod import Action, Player
import math, random

class LLMStrategy(Player):
    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        # Cooperate if the ratio of own cooperative actions to total actions is greater than the opponent's.
        my_coops = sum([action == Action.C for action in self.history])
        opponent_coops = sum([action == Action.C for action in opponent.history])
        cooperation_ratio = my_coops / len(self.history) if len(self.history) > 0 else 0
        opponent_cooperation_ratio = opponent_coops / len(opponent.history) if len(opponent.history) > 0 else 0

        if cooperation_ratio > opponent_cooperation_ratio:
            return Action.C
        else:
            return Action.D
