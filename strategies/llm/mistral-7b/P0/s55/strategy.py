from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):
    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        if history_length == 0:
            return Action.C
        coop_count = sum(1 for move in self.history[-history_length:] if move == Action.C)
        opp_coop_count = sum(1 for move in opponent.history[-history_length:] if move == Action.C)
        my_average = coop_count / history_length if coop_count > 0 else 0
        opp_average = opp_coop_count / history_length if opp_coop_count > 0 else 0
        if my_average > opp_average:
            return Action.C
        elif my_average < opp_average:
            return Action.D
        else:
            return Action.random()
