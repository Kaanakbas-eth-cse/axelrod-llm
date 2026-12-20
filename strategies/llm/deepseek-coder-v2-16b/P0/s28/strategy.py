import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has not yet defected, cooperate
        if not 'D' in [action for action in opponent.history]:
            return axelrod.Action.C
        # If the opponent has defected, defect as well
        return axelrod.Action.D
