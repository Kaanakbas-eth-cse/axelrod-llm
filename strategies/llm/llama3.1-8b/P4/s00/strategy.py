from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) < 2:  # if not enough moves to determine strategy
            return SHARE
        share_count = my_moves.count(SHARE)
        keep_count = len(my_moves) - share_count
        ratio = share_count / (share_count + keep_count) if share_count + keep_count > 0 else 0
        if ratio > 0.8:  # if more than 80% of moves were SHARE
            return SHARE
        if ratio < 0.2:  # if less than 20% of moves were SHARE
            return SHARE
        return SHARE if self.rng.random() < 0.5 else KEEP  # random choice otherwise
