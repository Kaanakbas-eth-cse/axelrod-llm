import axelrod as ax
import random

class LLMStrategy(ax.Player):
    """
    A simple strategy for the iterated prisoner's dilemma tournament.
    It cooperates if the opponent cooperated in the previous round, 
    and defects if the opponent defected in the previous round.
    If there is no history, it starts by cooperating.
    """

    def strategy(self, opponent):
        if self.history and opponent.history and self.history[-1] == ax.Action.C and opponent.history[-1] == ax.Action.C:
            return ax.Action.C
        elif self.history and opponent.history and self.history[-1] == ax.Action.D and opponent.history[-1] == ax.Action.D:
            return ax.Action.D
        else:
            return ax.Action.C
