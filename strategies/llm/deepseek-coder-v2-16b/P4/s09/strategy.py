from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.rng.seed(0)  # Seed the random number generator for reproducibility

    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0 or len(their_moves) == 0:
            return SHARE  # First move is always SHARE

        # Calculate the frequency of SHARE in my_moves and their_moves
        my_share_count = my_moves.count(SHARE)
        their_share_count = their_moves.count(SHARE)

        # Determine the probability of sharing based on past actions
        share_probability = my_share_count / len(my_moves)
        their_share_probability = their_share_count / len(their_moves)

        # Make a decision based on the probabilities
        if self.rng.random() < 0.5:  # 50% chance to share
            return SHARE
        else:
            return KEEP
