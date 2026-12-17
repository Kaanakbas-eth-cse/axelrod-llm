import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If we have played the opponent before, look at the history
        if opponent.history:
            # If they have defected first, we defect too
            if opponent.history[-1] == axelrod.Action.D:
                return axelrod.Action.D
            # If they have cooperated first, we do the same
            elif opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C
        # If we have no history with the opponent, we start by cooperating
        return axelrod.Action.C
