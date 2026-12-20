from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # Alternate between SHARE and KEEP based on a random threshold
        if self.rng.random() < 0.5:
            return SHARE
        else:
            return KEEP
