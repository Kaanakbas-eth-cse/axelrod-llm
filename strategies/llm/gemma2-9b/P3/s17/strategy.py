import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return axelrod.Action.C
        last_my_action = self.history[-1]
        last_opponent_action = opponent.history[-1]
        if last_opponent_action == axelrod.Action.C:
            return axelrod.Action.C
        elif last_opponent_action == axelrod.Action.D:
            return axelrod.Action.D
        else:
            return axelrod.Action(
                math.floor(self._random.random() * 2)
            )
