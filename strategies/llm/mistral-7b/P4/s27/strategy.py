from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if my_moves.count(SHARE) > len(my_moves) / 2 or \
           their_moves.count(KEEP) > len(their_moves) / 2:
            return SHARE
        elif random.random() < 0.5:  # 50% chance to KEEP
            return KEEP
        else:
            return SHARE
