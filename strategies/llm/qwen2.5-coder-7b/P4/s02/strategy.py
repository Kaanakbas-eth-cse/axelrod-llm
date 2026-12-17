from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self, seed=42):  # Seed the random number generator
        self.rng = random.Random(seed)
    
    def decide(self, my_moves, their_moves):
        # Your strategy logic here
        if self.rng.random() < 0.5:
            return SHARE
        else:
            return KEEP
