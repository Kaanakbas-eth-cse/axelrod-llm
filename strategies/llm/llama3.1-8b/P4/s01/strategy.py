from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) < 2:
            return SHARE if random.random() < 0.5 else KEEP
        share_count = my_moves.count(SHARE)
        keep_count = len(my_moves) - share_count
        if share_count > keep_count:
            return SHARE
        elif share_count < keep_count:
            return KEEP
        else:
            return SHARE if random.random() < 0.5 else KEEP
