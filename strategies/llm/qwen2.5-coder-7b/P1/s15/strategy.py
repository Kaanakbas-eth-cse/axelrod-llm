import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C  # Start by cooperating
        if len(self.history) == 1:
            return opponent.history[0]  # Mimic the opponent's first move
        if self._random.random() < 0.1:  # 10% chance to be random
            return axl.Action.C if self._random.random() < 0.5 else axl.Action.D
        else:
            return opponent.history[-1]  # Otherwise, mimic the opponent's last move
