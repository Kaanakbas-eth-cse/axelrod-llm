from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    """Logical Loss Minimization strategy for the Prisoner's Dilemma game"""

    def __init__(self, id, name="LLMStrategy", version="v0.1"):
        super().__init__(id, name, version)

    def strategy(self, opponent):
        """Returns action to take given the current opponent"""
        self_history = self.history[1:] if self.history else []
        opp_history = opponent.history[1:] if opponent.history else []

        # Count number of cooperative moves by self and opponent
        self_coop = len([a for a in self_history if a == Action.C])
        opp_coop = len([a for a in opp_history if a == Action.C])

        # Check if both players have cooperated more than they have defected
        if self_coop > len(self_history) - self_coop and opp_coop > len(opp_history) - opp_coop:
            return Action.C  # Cooperate

        # Randomly defect if both players have defected equally or one has defected more
        random_number = self._random.random()
        if (len(self_history) - self_coop) >= (len(opp_history) - opp_coop):
            return Action.D if random_number < 0.5 else Action.C
        else:
            return Action.D if random_number >= 0.5 else Action.C
