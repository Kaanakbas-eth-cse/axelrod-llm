import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        if len(self.history) < 2:
            return axl.Action.D
        last_opponent_action = opponent.history[-1]
        if last_opponent_action == axl.Action.C:
            return axl.Action.C
        else:
            return axl.Action.D
