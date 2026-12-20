from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # Always share with the first player to make the first move
        if not my_moves:
            return SHARE
        # Randomly decide for subsequent moves
        return SHARE if self.rng.random() < 0.5 else KEEP
