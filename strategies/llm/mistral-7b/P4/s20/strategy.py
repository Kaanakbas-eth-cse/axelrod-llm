from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # Start by sharing and then mimic the opponent's previous move
        if not my_moves or not their_moves:
            return SHARE
        else:
            # Mimic the opponent's previous move
            return their_moves[-1] if their_moves[-1] in (SHARE, KEEP) else SHARE
