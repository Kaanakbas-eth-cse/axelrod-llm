import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has a history, use the tit_for_tat strategy
        if opponent.history:
            # If the opponent has defected in the previous round, defect this round
            if opponent.history[-1] == axelrod.Action.D:
                return axelrod.Action.D
            # Otherwise, cooperate
            else:
                return axelrod.Action.C
        # If the opponent has no history, cooperate to start
        else:
            return axelrod.Action.C
