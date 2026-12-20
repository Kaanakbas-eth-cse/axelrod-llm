from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    """
    LLMStrategy for the iterated prisoner's dilemma game.
    """

    def strategy(self, opponent):
        """
        Chooses action C or D based on history.
        """
        past_opponent_moves = opponent.history[-100:]
        past_self_moves = self.history[-100:]

        # Count the number of C moves by self and opponent.
        self_c_count = sum(1 for move in past_self_moves if move == Action.C)
        opponent_c_count = sum(1 for move in past_opponent_moves if move == Action.C)

        # Compute the fraction of C moves by self and opponent.
        self_c_fraction = self_c_count / 100
        opponent_c_fraction = opponent_c_count / 100

        # Choose action based on the fractions of C moves.
        if self_c_fraction > opponent_c_fraction and self_c_fraction > 0.5:
            return Action.C
        else:
            # Introduce some randomness to the strategy.
            if self._random.random() < math.exp(4 * (opponent_c_fraction - 0.5)):
                return Action.D
        return Action.C
