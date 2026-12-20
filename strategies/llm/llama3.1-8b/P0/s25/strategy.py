import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        """
        Simulates the past actions of the opponent and adjusts its strategy
        accordingly, while incorporating random elements.

        Args:
            opponent (ax.Player): The opponent's strategy in the current match.

        Returns:
            ax.Action: Either C (cooperate) or D (defect) based on the calculated
            probability of cooperation.
        """

        # Get a copy of the opponent's history, as it might be modified during
        # the calculation
        opponent_history = opponent.history[:]

        # Calculate the number of rounds the opponent has cooperated in the
        # last 20 rounds
        opponent_coops = sum(1 for action in opponent_history[-20:] if action == ax.Action.C)

        # Calculate the probability of the opponent cooperating in the next
        # round, based on the past 20 rounds
        opponent_coop_prob = opponent_coops / 20

        # Incorporate randomness to the probability
        opponent_coop_prob *= self._random.random() + 0.1

        # Cooperate with a certain probability
        if self._random.random() < opponent_coop_prob:
            return ax.Action.C
        else:
            return ax.Action.D
