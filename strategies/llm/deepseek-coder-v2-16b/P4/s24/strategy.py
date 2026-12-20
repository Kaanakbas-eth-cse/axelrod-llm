from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE
        my_last_move = my_moves[-1]
        their_last_move = their_moves[-1]
        if my_last_move == SHARE and their_last_move == SHARE:
            return SHARE
        elif my_last_move == SHARE and their_last_move == KEEP:
            return SHARE if self.rng.random() < 0.7 else KEEP
        elif my_last_move == KEEP and their_last_move == SHARE:
            return KEEP if self.rng.random() < 0.7 else SHARE
        else:
            return KEEP
