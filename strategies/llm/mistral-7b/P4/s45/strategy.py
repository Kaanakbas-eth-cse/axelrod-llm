from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()
        self.score = 0

    def decide(self, my_moves, their_moves):
        if len(my_moves) > 100 and len(their_moves) > 100:
            past_my_shares = sum(1 for move in my_moves if move == SHARE)
            past_their_keeps = sum(1 for move in their_moves if move == KEEP)
            if past_my_shares > past_their_keeps:
                return SHARE
        return KEEP
