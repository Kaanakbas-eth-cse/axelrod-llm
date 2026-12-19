import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return axelrod.Action.C
        else:
            past_opponent_action = opponent.history[-1]
            if past_opponent_action == axelrod.Action.C:
                return axelrod.Action.C
            elif past_opponent_action == axelrod.Action.D:
                return axelrod.Action.D
            else:
                return axelrod.Action(self._random.random() < 0.1) * axelrod.Action.D + (1 - self._random.random() < 0.1) * axelrod.Action.C
