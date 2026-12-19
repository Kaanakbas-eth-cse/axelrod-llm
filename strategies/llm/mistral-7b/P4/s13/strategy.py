from exchange import Trader, SHARE, KEEP
from random import randint, seed

class MyTrader(Trader):
    def __init__(self):
        self.rng = randint
        seed(hash(repr(id(self))))  # seed the random number generator for each new trader

    def decide(self, my_moves, their_moves):
        if any(my_move == SHARE and their_move == KEEP for my_move, their_move in zip(my_moves[-2:], their_moves[-2:])):
            return KEEP
        return SHARE
