from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.rng.seed(42)  # Seed the random number generator for consistency

    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0:
            return SHARE  # Initial choice can be arbitrary
        if self.rng.random() < 0.5:
            return SHARE
        else:
            return KEEP
