from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):

    def __init__(self):
        self.rng = random.Random()
        self.rng.seed()

    def decide(self, my_moves, their_moves):
        if sum(my_moves) > sum(their_moves):
            return KEEP
        elif sum(my_moves) < sum(their_moves):
            return SHARE
        else:
            # In case of a tie, the strategy will randomly choose between SHARE and KEEP
            if self.rng.random() < 0.5:
                return SHARE
            else:
                return KEEP
