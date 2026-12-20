import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # If the opponent has always cooperated, cooperate as well
        if len(opponent.history) >= 2 and opponent.history[-2:] == ['C', 'C']:
            return ax.Action.C
        # If the opponent has defected in the last two rounds, defect
        if len(opponent.history) >= 2 and opponent.history[-2:] == ['D', 'D']:
            return ax.Action.D
        # Otherwise, choose a random action
        return random.choice([ax.Action.C, ax.Action.D])
