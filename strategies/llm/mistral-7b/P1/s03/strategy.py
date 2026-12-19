from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        cooperation_count = sum(1 for r in zip(self.history[-history_length:], opponent.history[-history_length:]) if r[0] == Action.C and r[1] == Action.C)

        if cooperation_count > history_length // 2:
            return Action.C
        else:
            return Action.D
