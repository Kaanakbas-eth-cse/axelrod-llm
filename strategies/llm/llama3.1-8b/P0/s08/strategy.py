import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # If this is the first move, cooperate
        if len(self.history) == 1:
            return ax.Action.C

        # Count the number of times the opponent has cooperated and defected
        opponent_coop = len([move for move in opponent.history if move == ax.Action.C])
        opponent_defect = len([move for move in opponent.history if move == ax.Action.D])

        # If the opponent has mostly cooperated, cooperate; otherwise, defect
        if opponent_coop > opponent_defect:
            return ax.Action.C
        else:
            return ax.Action.D
