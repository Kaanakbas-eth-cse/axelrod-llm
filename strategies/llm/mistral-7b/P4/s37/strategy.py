from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # Choose SHARE if the opponent has chosen SHARE more often than KEEP,
        # or if the number of SHARE and KEEP is equal. Otherwise, choose KEEP.
        if sum(SHARE == move for move in (my_moves[-100:] + their_moves[-100:])) > sum(KEEP == move for move in (my_moves[-100:] + their_moves[-100:])):
            return SHARE
        else:
            return KEEP
