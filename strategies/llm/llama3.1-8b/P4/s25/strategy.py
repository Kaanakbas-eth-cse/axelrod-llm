from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.coop_ratio = 0.0

    def decide(self, my_moves, their_moves):
        if not my_moves:  # If no previous moves, choose randomly
            return self.rng.random() < 0.5 and SHARE or KEEP

        # Calculate cooperation ratio
        my_shares = sum(m == SHARE for m in my_moves)
        coop_ratio = my_shares / len(my_moves)

        # Update cooperation ratio
        self.coop_ratio = (self.rng.random() * 0.1 + 0.05) if my_shares < len(my_moves) // 2 else (self.rng.random() * 0.05 + 0.3)

        # Choose action based on cooperation ratio and previous moves
        return (self.rng.random() < self.coop_ratio and SHARE or KEEP) if their_moves[-1] == SHARE else KEEP
