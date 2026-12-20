from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM Strategy"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        self_coop = sum(action == Action.C for action in self.history[-history_length:])
        opp_coop = sum(action == Action.C for action in opponent.history[-history_length:])
        coop_ratio = opp_coop / (self_coop + opp_coop) if self_coop + opp_coop > 0 else 0.5

        if coop_ratio > 0.8:
            return Action.C
        elif coop_ratio > 0.6:
            return Action.D if random.random() < 0.2 else Action.C
        else:
            return Action.D
