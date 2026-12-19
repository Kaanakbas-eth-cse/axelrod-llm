from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not their_moves:
            return SHARE
        if their_moves[-1] == SHARE:
            return SHARE
        else:
            return SHARE if self.rng.random() < 0.1 else KEEP
