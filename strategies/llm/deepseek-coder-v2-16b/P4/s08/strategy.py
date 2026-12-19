from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.rng.seed(0)  # Seeding the random number generator for reproducibility

    def decide(self, my_moves, their_moves):
        # If the other player has always chosen KEEP, always choose SHARE
        if all(move == KEEP for move in their_moves):
            return SHARE
        # If the other player has chosen SHARE at least once, and the history is not all SHARE,
        # choose SHARE with a probability based on the history of their moves
        elif SHARE in their_moves:
            if self.rng.random() < len(their_moves) / (len(their_moves) + 1):
                return SHARE
        # Otherwise, choose KEEP
        return KEEP
