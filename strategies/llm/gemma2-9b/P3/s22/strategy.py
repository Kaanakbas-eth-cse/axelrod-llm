import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        last_action = self.history[-1]
        if last_action == axelrod.Action.C:
            return axelrod.Action.C
        elif last_action == axelrod.Action.D:
            return axelrod.Action.D
        else:
            return axelrod.Action(self._random.random() < 0.5)
