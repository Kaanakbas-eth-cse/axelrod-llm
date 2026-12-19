from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0:
            return SHARE if self.rng.random() < 0.5 else KEEP
        
        share_ratio = my_moves.count(SHARE) / len(my_moves)
        return KEEP if share_ratio < 0.45 else SHARE
