from exchange import Trader, SHARE, KEEP
import random
import math

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # Start by sharing and mimic the opponent's previous move
        if not my_moves or not their_moves:
            return SHARE

        if len(my_moves) > 0 and len(their_moves) > 0:
            if my_moves[-1] == their_moves[-1]:
                return my_moves[-1]
            else:
                return SHARE if their_moves[-1] == KEEP else KEEP
