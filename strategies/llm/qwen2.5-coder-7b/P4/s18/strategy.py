from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random(42)  # Seed the random number generator

    def decide(self, my_moves, their_moves):
        # Example strategy: always share
        return SHARE
