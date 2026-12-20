import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            # If no history, cooperate with probability 0.5
            return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D
        else:
            # If last action was cooperate, cooperate again
            if opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C
            # If last action was defect, defect in response
            else:
                return axelrod.Action.D
