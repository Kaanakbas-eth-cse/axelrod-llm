from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # If my past moves are predominantly SHARE (80% or more), choose SHARE
        if sum(1 for move in my_moves if move == SHARE) / len(my_moves) >= 0.8:
            return SHARE
        else:
            # Otherwise, choose KEEP
            return KEEP
