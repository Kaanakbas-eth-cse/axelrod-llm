from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()
        self.my_moves = []
        self.their_moves = []

    def decide(self, my_moves, their_moves):
        self.my_moves.extend(my_moves)
        self.their_moves.extend(their_moves)

        if not my_moves and not their_moves:
            # If it's the first round, random choice
            return self.rng.random() < 0.5 and SHARE or KEEP

        # Analyze past moves to make decisions
        self_share = sum([1 for move in self.my_moves if move == SHARE])
        other_share = sum([1 for move in their_moves if move == SHARE])

        if self_share > other_share:
            # If you've shared more, keep
            return KEEP
        elif self_share < other_share:
            # If opponent has shared more, share
            return SHARE
        else:
            # If the number of shares is equal, random choice
            return self.rng.random() < 0.5 and SHARE or KEEP
