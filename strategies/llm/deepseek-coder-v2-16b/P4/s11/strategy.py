from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE  # First move is always SHARE
        if self.rng.random() < 0.5:  # 50% chance to share
            return SHARE
        else:
            return KEEP
