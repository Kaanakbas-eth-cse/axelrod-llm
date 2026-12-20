import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has a history, check if they have defected in the last 5 rounds
        if opponent.history:
            if opponent.history[-5:].count('D') > 0:
                return axelrod.Action.D
        # If the opponent has not defected in the last 5 rounds, cooperate
        return axelrod.Action.C
