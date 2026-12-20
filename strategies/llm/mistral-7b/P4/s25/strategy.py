from exchange import Trader, SHARE, KEEP
import random as random_lib
import math

class MyTrader(Trader):
    def __init__(self):
        self.rng = random_lib.Random()

    def decide(self, my_moves, their_moves):
        # Randomly choose SHARE or KEEP with equal probability
        choice = self.rng.random() > 0.5 and SHARE or KEEP
        return choice
