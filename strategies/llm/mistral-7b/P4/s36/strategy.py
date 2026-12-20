from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):

    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if len(my_moves) > 0 and len(their_moves) > 0:
            num_share_my = sum(1 for move in my_moves if move == SHARE)
            num_share_their = sum(1 for move in their_moves if move == SHARE)
            if num_share_my > num_share_their:
                return SHARE
            elif num_share_their > num_share_my:
                return KEEP
        return self.rng.choice([SHARE, KEEP])
