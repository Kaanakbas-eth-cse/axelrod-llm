from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves:
            return SHARE
        else:
            return SHARE if random.random() < 0.3 else KEEP
