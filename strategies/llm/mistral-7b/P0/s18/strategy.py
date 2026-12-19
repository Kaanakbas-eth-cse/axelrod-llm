from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    """
    A simple LLM strategy. This strategy cooperates initially, then switches to defecting after some number of rounds.
    """

    name = "SimpleLLM"

    def strategy(self, opponent):
        """
        Chooses an action to take, based on the history of the game.
        """

        # Initialize a counter for the number of previous cooperative actions
        cooperative_count = 0

        # Iterate through the history
        for action in self.history:
            # If the opponent cooperated in the previous round, increment the counter
            if action == Action.C and opponent.history[-1] == Action.C:
                cooperative_count += 1

        # Decide on the action based on the counter
        if cooperative_count > len(self.history) // 2:
            # If more than half of the previous actions were cooperative, defect
            return Action.D
        else:
            # Otherwise, cooperate
            return Action.C
