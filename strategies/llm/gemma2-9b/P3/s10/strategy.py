import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
