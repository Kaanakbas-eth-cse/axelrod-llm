from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # If it's the first move, choose SHARE
        if not my_moves or not their_moves:
            return SHARE
        # If the other player has chosen SHARE more than half the time, switch to KEEP
        if their_moves.count(SHARE) / len(their_moves) > 0.5:
            return KEEP
        # Otherwise, continue with SHARE
        return SHARE
