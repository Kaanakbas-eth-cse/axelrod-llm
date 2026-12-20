import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has cooperated at least once, use tit-for-tat
        if 'C' in opponent.history:
            return opponent.history[-1]
        # Otherwise, cooperate to start
        else:
            return axelrod.Action.C
