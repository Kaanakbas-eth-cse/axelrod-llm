import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C
        if opponent.history[-1] == axelrod.Action.D:
            if len(opponent.history) > 1 and opponent.history[-2] == axelrod.Action.D:
                return axelrod.Action.D
            else:
                return axelrod.Action.D if random.random() < 0.05 else axelrod.Action.C
        return axelrod.Action.C
