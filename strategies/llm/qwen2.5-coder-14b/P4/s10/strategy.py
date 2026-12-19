from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not their_moves:
            return SHARE
        if self.rng.random() < 0.05:
            return random.choice([SHARE, KEEP])
        return their_moves[-1]
