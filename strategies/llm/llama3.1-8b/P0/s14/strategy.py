import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If we haven't interacted before, cooperate
        if len(opponent.history) == 0:
            return axelrod.Action.C
        else:
            # Otherwise, mirror the opponent's last action
            return opponent.history[-1]
