import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        if self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        elif self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        elif self.history[-1] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.D
        else:
            if self._random.random() < 0.9:  # 90% chance to defect if not cooperated in the last round
                return axelrod.Action.D
            else:
                return axelrod.Action.C
