from axelrod import Player, Action, Game
import random, math

class LLMStrategy(Player):

    def __init__(self, deterministic=0.0):
        super().__init__(deterministic=deterministic)
        self.random = self._random

    def strategy(self, opponent):
        # Probability of cooperating decreases over time
        cooperate_prob = max(0.5 - math.sqrt(self.turn + 1), 0)
        # Randomly cooperate or defect with a probability of 0.05 each
        choice = self.random.random() if self.random.random() < 0.05 else cooperate_prob
        return Action.C if choice > 0.5 else Action.D
