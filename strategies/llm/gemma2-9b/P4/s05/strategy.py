from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        share_count = sum(1 for move in their_moves if move == SHARE)
        keep_count = sum(1 for move in their_moves if move == KEEP)
        
        if len(their_moves) > 0: 
            avg_share = share_count / len(their_moves)
            avg_keep = keep_count / len(their_moves)
            if self.rng.random() < avg_share:
                return SHARE
            else:
                return KEEP
        else: 
            return KEEP
