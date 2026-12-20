import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return axl.Action.C
        if self.history[-1] == axl.Action.C and opponent.history[-1] == axl.Action.C:
            return axl.Action.C
        return axl.Action.D
