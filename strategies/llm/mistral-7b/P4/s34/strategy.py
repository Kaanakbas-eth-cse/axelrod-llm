from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if my_moves[-1] == their_moves[-1] and my_moves[-1] != KEEP:
            # If both participants have been sharing and didn't keep lately, continue sharing
            return SHARE

        # If one or both participants have kept recently, choose keeping to maximize payoff
        return KEEP
