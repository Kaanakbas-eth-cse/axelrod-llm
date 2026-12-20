from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # Example strategy: Share with a 50% probability
        return SHARE if self.rng.random() < 0.5 else KEEP
