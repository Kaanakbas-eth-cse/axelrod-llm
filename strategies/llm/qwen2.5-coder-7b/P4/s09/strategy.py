from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()
        self.rng.seed(42)  # Seed the random number generator for reproducibility

    def decide(self, my_moves, their_moves):
        # Example strategy: share 80% of the time and keep 20% of the time
        if self.rng.random() < 0.8:
            return SHARE
        else:
            return KEEP
