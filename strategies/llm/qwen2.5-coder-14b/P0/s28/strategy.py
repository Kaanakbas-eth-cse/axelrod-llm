import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        defection_rate = opponent.history.count(axelrod.Action.D) / len(opponent.history)
        if defection_rate > 0.5:
            return axelrod.Action.D
        elif self._random.random() < 0.1:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
