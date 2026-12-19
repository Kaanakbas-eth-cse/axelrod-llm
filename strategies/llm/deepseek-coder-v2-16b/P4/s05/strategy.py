from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self, seed=None):
        super().__init__()
        self.rng = random.Random(seed)

    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE
        if sum(their_moves) / len(their_moves) > 0.5:
            return SHARE
        return SHARE if self.rng.random() < 0.5 else KEEP
