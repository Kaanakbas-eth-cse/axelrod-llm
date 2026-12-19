from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()  # Initialize the random number generator
        self.rng.seed(42)  # Seed the random number generator with a fixed value

    def decide(self, my_moves, their_moves):
        # Use the seeded random number generator to make a decision
        if self.rng.random() < 0.5:
            return SHARE
        else:
            return KEEP
