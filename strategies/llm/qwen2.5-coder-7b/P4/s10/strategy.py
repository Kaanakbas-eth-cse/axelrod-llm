from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()  # Create a random number generator
        self.rng.seed(42)  # Seed the random number generator with a fixed seed

    def decide(self, my_moves, their_moves):
        # Simple strategy: share 70% of the time and keep 30% of the time
        if self.rng.random() < 0.7:
            return SHARE
        else:
            return KEEP
