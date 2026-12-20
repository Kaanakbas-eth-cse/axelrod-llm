from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if not my_moves:  # If it's the first move, share to encourage cooperation
            return SHARE
        # Otherwise, mirror the opponent's previous move
        return their_moves[-1]
