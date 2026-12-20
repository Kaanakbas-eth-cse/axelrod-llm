from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves or their_moves[-1] != SHARE:
            return SHARE
        if len(my_moves) == 1 or len(their_moves) == 1:
            if self.rng.random() < 0.5:
                return SHARE
            else:
                return KEEP
        if my_moves[-1] == their_moves[-2] == SHARE:
            return SHARE
        else:
            return KEEP
