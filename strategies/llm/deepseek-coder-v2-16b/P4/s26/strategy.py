from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE
        # If the other player has always chosen SHARE, return SHARE
        if all(move == SHARE for move in their_moves):
            return SHARE
        # Otherwise, return SHARE with a 50% chance
        if self.rng.random() < 0.5:
            return SHARE
        else:
            return SHARE
