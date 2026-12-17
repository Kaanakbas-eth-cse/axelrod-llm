from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()
        self.rounds_played = 0

    def decide(self, my_moves, their_moves):
        self.rounds_played += 1
        if self.rounds_played % 2 == 0:
            return KEEP
        else:
            return SHARE
