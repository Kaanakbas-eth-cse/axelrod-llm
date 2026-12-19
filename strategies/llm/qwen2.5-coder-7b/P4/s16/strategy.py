from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random(42)  # Seed the random number generator

    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0:
            return SHARE  # Start by sharing in the first round
        else:
            # Example strategy: share if the opponent has shared more often
            share_count = their_moves.count(SHARE)
            keep_count = their_moves.count(KEEP)
            if share_count > keep_count:
                return SHARE
            else:
                return KEEP
