from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        rounds_played = len(my_moves) + 1
        if rounds_played <= 80:
            return SHARE
        else:
            return KEEP
