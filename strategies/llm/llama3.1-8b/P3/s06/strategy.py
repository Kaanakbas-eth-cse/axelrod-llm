import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if self.history and self.history[-1] == axelrod.Action.C:
            # Cooperate if the previous round was a cooperation
            return axelrod.Action.C
        elif self.history and self.history[-1] == axelrod.Action.D:
            # Defect if the previous round was a defection, with a probability
            # to cooperate if opponent's last action was a defection
            if opponent.history and opponent.history[-1] == axelrod.Action.D:
                if self._random.random() < 0.1:
                    return axelrod.Action.C
            return axelrod.Action.D
        else:
            # Cooperate in the first round, or if both players haven't played yet
            if opponent.history and opponent.history == [axelrod.Action.C]:
                return axelrod.Action.C
            elif self._random.random() < 0.2:
                return axelrod.Action.C
            return axelrod.Action.D
