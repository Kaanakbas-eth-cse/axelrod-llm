from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    name = "LLM"

    def strategy(self, opponent):
        my_actions = self.history[-100:]
        opp_actions = opponent.history[-100:]
        cooperative_ratio = sum(1 for action in my_actions + opp_actions if action == Action.C) / (200 * 2)

        if cooperative_ratio > 0.75:
            return Action.D
        elif random.random() < math.exp(-(cooperative_ratio - 0.75)**2):
            return Action.D
        else:
            return Action.C
