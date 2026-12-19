import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C
        if len(self.history) > 0 and len(opponent.history) > 0:
            if self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C
            elif self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.D:
                if self._random.random() < 0.7:
                    return axelrod.Action.C
                else:
                    return axelrod.Action.D
            elif self.history[-1] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.C:
                if self._random.random() < 0.7:
                    return axelrod.Action.D
                else:
                    return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:
            return axelrod.Action.D
