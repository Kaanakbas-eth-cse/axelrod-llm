from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # If this is the first round or they never cooperated, stick to tit-for-tat
        if len(my_moves) == 0 or (my_moves[-1] == SHARE and their_moves[-1] == KEEP):
            return KEEP if random.random() < 0.9 else SHARE
        # If they cooperated last round, reciprocate their last move
        else:
            return SHARE if their_moves[-1] == SHARE else KEEP
