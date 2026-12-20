from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if random.random() < 0.5:
            return SHARE
        else:
            return KEEP
