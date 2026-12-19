from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM Cooperation Strategy"
    version = "1.0"

    def strategy(self, opponent):
        threshold = 0.7
        cooperation_count = sum(1 for action in self.history if action == Action.C)
        opponent_cooperation_count = sum(1 for action in opponent.history if action == Action.C)
        my_cooperation_rate = cooperation_count / len(self.history) if self.history else 0
        opponent_cooperation_rate = opponent_cooperation_count / len(opponent.history) if opponent.history else 0

        # Cooperate if the rate of cooperation with me is above the threshold or if the rate of cooperation by the opponent is below the threshold
        return Action.C if (my_cooperation_rate > threshold or opponent_cooperation_rate < threshold) else Action.D
