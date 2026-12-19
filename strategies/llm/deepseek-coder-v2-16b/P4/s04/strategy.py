from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.rng.seed(0)  # Seed the random number generator for reproducibility

    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE  # Share on the first move if no history
        if sum(their_moves) > len(their_moves) / 2:  # If the other player has shared more than half the time
            return SHARE
        else:
            return SHARE if self.rng.random() < 0.5 else KEEP  # Share or keep with 50% probability
