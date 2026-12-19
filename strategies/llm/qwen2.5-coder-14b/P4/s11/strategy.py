from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        # Seed the random number generator for reproducibility
        self.rng = random.Random(42)  # Using a fixed seed for reproducibility

    def decide(self, my_moves, their_moves):
        if not their_moves:
            # Start by sharing
            return SHARE
        else:
            # Mimic the opponent's last move
            return their_moves[-1]
