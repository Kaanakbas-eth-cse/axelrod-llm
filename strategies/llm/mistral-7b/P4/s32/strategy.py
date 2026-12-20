from exchange import Trader, SHARE, KEEP
import random
import math

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()
        self.counts = [0, 0]  # number of SHARE and KEEP choices made by opponent

    def decide(self, my_moves, their_moves):
        if len(their_moves) > 0:
            self.counts[their_moves[-1] + 1] += 1
        choices = ['SHARE', 'KEEP']
        if self.counts[0] > self.counts[1] or (self.counts[0] == self.counts[1] and self.rng.random() < 0.5):
            return SHARE
        return KEEP
