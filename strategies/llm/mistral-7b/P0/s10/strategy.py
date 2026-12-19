from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    """
    A mix of random and Tit-for-Tat strategy for the iterated prisoner's dilemma tournament.
    """

    name = "LLMStrategy"

    def strategy(self, opponent):
        """
        Returns Axelrod.Action.C or .D based on strategy.
        """
        history_len = min(100, len(self.history) + len(opponent.history))
        # If less than 100 actions have been played, use random strategy
        if history_len < 100:
            return Action.C if self._random.random() > 0.5 else Action.D

        # If opponent has defected more than cooperated in the last 100 actions, defect
        if sum(1 for move in opponent.history[-100:-1] if move == Action.D) > sum(1 for move in opponent.history[-100:-1] if move == Action.C):
            return Action.D

        # Otherwise, cooperate
        return Action.C
