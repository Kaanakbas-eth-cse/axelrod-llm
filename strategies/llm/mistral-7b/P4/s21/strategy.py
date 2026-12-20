from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # If the opponent's previous move was SHARE, I will SHARE as well
        if SHARE in their_moves[-1:]:
            return SHARE

        # If the opponent has kept more than they have shared, they are more likely to KEEP
        if sum([1 if move == KEEP else 0 for move in their_moves]) > sum([1 if move == SHARE else 0 for move in their_moves]):
            return KEEP

        # If the opponent has kept less than me, they are more likely to SHARE
        if sum([1 if move == KEEP else 0 for move in my_moves]) > sum([1 if move == KEEP else 0 for move in their_moves]):
            return SHARE

        # In all other cases, I randomly decide between SHARE and KEEP
        return KEEP if self.rng.random() > 0.5 else SHARE
