from exchange import Trader, SHARE, KEEP
from random import randint

class MyTrader(Trader):
    def __init__(self, rng=None):
        self.rng = rng if rng is not None else randint

    def decide(self, my_moves, their_moves):
        # Keep a majority of 60% as SHARE and rest as KEEP
        threshold = int(len(my_moves) * 0.6)
        if my_moves.count(SHARE) >= threshold:
            return SHARE
        else:
            return KEEP
