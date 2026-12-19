from exchange import Trader, SHARE, KEEP
import math, random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(their_moves) == 0:
            return SHARE
        previous_move = their_moves[-1]
        if self.rng.random() < 0.05:
            return KEEP if previous_move == SHARE else SHARE
        return SHARE if previous_move == SHARE else KEEP
