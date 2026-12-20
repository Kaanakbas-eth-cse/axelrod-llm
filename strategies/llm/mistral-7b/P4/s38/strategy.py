from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) > 50 and len(their_moves) > 50:
            # If we have enough past moves to analyze, make a decision based on the ratio of SHARE to KEEP choices in the recent past
            share_ratio = sum(1 for move in my_moves[-50:] if move == SHARE) / 50
            return SHARE if share_ratio > 0.6 else KEEP

        # Otherwise, make a random choice
        return random.choice([SHARE, KEEP])
