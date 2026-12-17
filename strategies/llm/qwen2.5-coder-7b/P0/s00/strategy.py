import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        elif len(self.history) < 200:
            return axl.Action.C if random.random() < 0.9 else axl.Action.D
        else:
            return axl.Action.C if opponent.history.count(axl.Action.C) > opponent.history.count(axl.Action.D) else axl.Action.D
