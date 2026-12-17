import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axl.Action.C
        last_opponent_action = opponent.history[-1]
        if last_opponent_action == axl.Action.C:
            return axl.Action.C if self._random.random() > 0.05 else axl.Action.D
        else:
            return axl.Action.D if self._random.random() > 0.05 else axl.Action.C
