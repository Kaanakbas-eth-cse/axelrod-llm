from exchange import Trader, SHARE, KEEP
import random as rand

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = rand.Random()

    def decide(self, my_moves, their_moves):
        # Keep a majority of SHARE choices to encourage sharing
        my_share_count = sum(1 for move in my_moves if move == SHARE)
        their_share_count = sum(1 for move in their_moves if move == SHARE)

        # Favor sharing more when the opponent has shared less in the past
        opponent_bias = min(1 - (their_share_count / len(their_moves)), 0.5)

        # Randomly decide between sharing and keeping based on the bias
        return SHARE if self.rng.random() < opponent_bias else KEEP
