from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(their_moves) < 2:  
            return SHARE  
        keep_count = their_moves.count(KEEP)
        
        if keep_count >= 1.5 * len(their_moves):
            return KEEP
        else:
            return SHARE if self.rng.random() < 0.3 else KEEP
