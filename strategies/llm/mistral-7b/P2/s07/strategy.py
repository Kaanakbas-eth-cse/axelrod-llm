from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        my_actions = [action for action in self.history if action is Action.C]
        opp_actions = [action for action in opponent.history if action is Action.C]
        cooperative_ratio = len(my_actions) / len(self.history) if self.history else 0
        cooperative_opp_ratio = len(opp_actions) / len(opponent.history) if opponent.history else 0

        if len(self.history) >= 200 and cooperative_ratio > 0.7:
            return Action.C
        elif len(self.history) >= 200 and cooperative_opp_ratio > 0.7:
            return Action.D
        elif random.random() < math.exp(2 * (cooperative_opp_ratio - 0.7)):
            return Action.C
        else:
            return Action.D
