from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if len(their_moves) == 0:
            return SHARE
        if len(their_moves) < 200:
            share_rate = len([move for move in their_moves if move == SHARE]) / len(their_moves)
            if share_rate >= 0.5:
                return SHARE
        return KEEP
