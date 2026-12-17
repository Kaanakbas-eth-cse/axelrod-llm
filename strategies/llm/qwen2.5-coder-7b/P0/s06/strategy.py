import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axl.Action.C
        else:
            last_opponent_move = opponent.history[-1]
            if self._random.random() < 0.1:  # 10% chance to defect randomly
                return axl.Action.D
            else:
                return last_opponent_move
