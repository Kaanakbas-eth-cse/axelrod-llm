from exchange import Trader, SHARE, KEEP
import random
import time

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.rng.seed(time.time())

    def decide(self, my_moves, their_moves):
        if len(my_moves) < 100:
            return self.rng.choice([SHARE, KEEP])
        else:
            return SHARE
