from axelrod import Player, Action, INDEFINITE
import random
import math

class LLMStrategy(Player):

    def __init__(self, id=None):
        super().__init__(id=id)

    def strategy(self, opponent):
        # Cooperate in the beginning and after every 50 rounds
        if self.turn % 50 == 0 or self.turn == 1:
            return Action.C
        else:
            # Otherwise, cooperate if the opponent cooperated in the last round
            if opponent.history[-1] == Action.C:
                return Action.C
            else:
                # Otherwise, defect with a certain probability (40%)
                return Action.D if self._random.random() < 0.4 else Action.C
