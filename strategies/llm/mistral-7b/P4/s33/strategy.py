from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # Keep a majority of SHARE choices
        if sum([SHARE in move for move in my_moves[-100:]]) > sum([SHARE in move for move in their_moves[-100:]]):
            return SHARE

        # Mimic other strategies (copy) with a probability of 0.5
        if self.rng.random() < 0.5:
            return random.choice([SHARE, KEEP])

        # Choose KEEP to avoid being exploited by other strategies
        return KEEP
