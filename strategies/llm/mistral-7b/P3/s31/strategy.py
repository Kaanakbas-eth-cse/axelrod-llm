from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):

    def __init__(self, id, name='LLM', version='1.0'):
        Player.__init__(self, id, name, version)

    def strategy(self, opponent):
        history = self.history + opponent.history
        moves = [a for a in history if a == Action.C]
        mistakes = math.ceil(len(history) * 0.05)
        flipped_moves = random.sample(moves, mistakes)
        actual_moves = set(history) - set(flipped_moves)
        coop_count = len(actual_moves)

        if coop_count > 250 or len(history) < 250:
            return Action.C

        if coop_count < 230:
            return Action.D

        return Action.C if opponent.score < self.score else Action.D
