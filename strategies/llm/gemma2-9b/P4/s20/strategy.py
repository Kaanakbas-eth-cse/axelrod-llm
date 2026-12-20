from exchange import Trader, SHARE, KEEP
import math

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) < 10:
            return SHARE
        else:
            share_ratio = sum(1 for move in my_moves if move == SHARE) / len(my_moves)
            return SHARE if self.rng.random() < share_ratio else KEEP
