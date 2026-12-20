from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE  # First move is to SHARE as there's no history yet
        my_last_move = my_moves[-1]
        their_last_move = their_moves[-1]
        
        # If the other player has a history of SHARE, return SHARE with a 60% chance
        # Otherwise, return KEEP with a 60% chance
        if their_last_move == SHARE:
            if self.rng.random() < 0.6:
                return SHARE
            else:
                return KEEP
        else:
            if self.rng.random() < 0.6:
                return KEEP
            else:
                return SHARE
