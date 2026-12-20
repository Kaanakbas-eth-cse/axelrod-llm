import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return axelrod.Action.C
        if random.random() < 0.5:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
