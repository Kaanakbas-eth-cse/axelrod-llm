from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not their_moves or their_moves[-1] == SHARE:
            return SHARE
        else:
            return SHARE if self.rng.random() < 0.5 else KEEP
