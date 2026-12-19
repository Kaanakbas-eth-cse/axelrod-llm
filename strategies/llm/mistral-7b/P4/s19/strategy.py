from exchange import Trader, SHARE, KEEP
import math
import random
import numpy as np

class MyTrader(Trader):
    def __init__(self):
        self.rng = np.random.RandomState()  # use numpy's random state instead of built-in random

    def decide(self, my_moves, their_moves):
        if my_moves[-1] == their_moves[-1] == SHARE:
            return SHARE
        elif my_moves[-1] == SHARE and their_moves[-1] == KEEP:
            return KEEP if sum(my_moves[-10:] == [KEEP]*10) > sum(their_moves[-10:] == [KEEP]*10) else SHARE
        elif my_moves[-1] == KEEP and their_moves[-1] == SHARE:
            return KEEP if sum(their_moves[-10:] == [KEEP]*10) > sum(my_moves[-10:] == [KEEP]*10) else SHARE
        else:
            return KEEP  # default to KEEP if neither condition is met
