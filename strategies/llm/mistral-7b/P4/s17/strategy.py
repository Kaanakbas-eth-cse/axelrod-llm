from exchange import Trader, SHARE, KEEP
import random
import math

class MyTrader(Trader):

    def __init__(self, id, name):
        Trader.__init__(self, id, name)
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # Check if the other participant has chosen SHARE more often than KEEP
        if sum(1 for move in their_moves if move == SHARE) > sum(1 for move in their_moves if move == KEEP):
            # If they've chosen SHARE more often, we'll keep the resources
            return KEEP
        else:
            # Otherwise, we'll share the resources
            return SHARE
