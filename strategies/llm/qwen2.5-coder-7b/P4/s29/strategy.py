from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # Simple strategy: random choice
        return SHARE if self.rng.random() < 0.5 else KEEP
