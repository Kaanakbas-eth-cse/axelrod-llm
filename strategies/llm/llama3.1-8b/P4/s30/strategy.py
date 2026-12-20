from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves:
            return SHARE
        else:
            if len(my_moves) == 1 or my_moves[-1] == their_moves[-1] == SHARE:
                return SHARE
            else:
                return SHARE if self.rng.random() < 0.5 else KEEP
