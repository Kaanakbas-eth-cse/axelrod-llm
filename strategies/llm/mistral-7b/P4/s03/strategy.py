from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):

    def __init__(self, id, rng):
        super().__init__(id, rng)

    def decide(self, my_moves, their_moves):
        if sum(my_moves + their_moves) >= 100:  # if more than half of past choices were SHARE
            return SHARE
        else:
            return KEEP
