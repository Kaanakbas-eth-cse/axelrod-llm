from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        my_share = my_moves.count(SHARE)
        their_share = their_moves.count(SHARE)
        their_kept = their_moves.count(KEEP)

        # weight for sharing based on relative payoff and probability of meeting again
        share_weight = (6 + (my_share - their_share) * 3) / (8 + (their_kept * 2))
        keep_weight = 1 - share_weight

        # choose sharing with probability based on weight
        if self.rng.random() < share_weight:
            return SHARE
        else:
            return KEEP
