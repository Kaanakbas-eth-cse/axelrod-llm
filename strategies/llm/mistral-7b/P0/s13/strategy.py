from axelrod import Player, Action
import random

class SimpleCooperator(Player):
    """
    Always cooperates, even if the opponent has defected in the past.
    """

    def strategy(self, opponent):
        return Action.C
