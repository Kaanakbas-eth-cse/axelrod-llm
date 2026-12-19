import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C
        if len(self.history) >= 1 and self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        if len(self.history) >= 1 and self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        if len(self.history) >= 1 and self.history[-1] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.D
        if len(self.history) >= 1 and self.history[-1] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.C
