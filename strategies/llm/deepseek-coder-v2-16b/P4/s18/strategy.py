from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.rng.seed(0)  # Seed the random number generator for reproducibility

    def decide(self, my_moves, their_moves):
        # If both have shared in the previous round, share again
        if my_moves and their_moves[-1] == SHARE:
            return SHARE
        # If one has kept in the previous round, keep to avoid loss
        elif my_moves and their_moves[-1] == KEEP:
            return KEEP
        # Otherwise, use a random decision to avoid being exploited
        else:
            if self.rng.random() < 0.5:
                return SHARE
            else:
                return KEEP
