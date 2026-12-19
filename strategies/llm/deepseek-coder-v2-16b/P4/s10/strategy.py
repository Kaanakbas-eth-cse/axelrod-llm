from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.rng.seed(0)  # Seed the random number generator for reproducibility

    def decide(self, my_moves, their_moves):
        # If the other player's moves are known, implement a strategy
        if their_moves:
            if their_moves[-1] == SHARE:
                return SHARE  # Cooperate if the other player has shared before
            else:
                if self.rng.random() < 0.7:  # With a 70% chance, share, otherwise keep
                    return SHARE
                else:
                    return KEEP
        else:
            return SHARE  # If no moves are known, start by sharing
