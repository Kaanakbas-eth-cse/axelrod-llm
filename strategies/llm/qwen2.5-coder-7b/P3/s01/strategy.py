import axelrod
import math
import random
class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        else:
            return random.choice([axelrod.Action.C, axelrod.Action.D])
