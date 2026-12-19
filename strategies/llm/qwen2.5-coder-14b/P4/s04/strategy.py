from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random(42)  # Seed the random number generator

    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0:
            return SHARE if self.rng.random() < 0.5 else KEEP
        if len(my_moves) == 1:
            if my_moves[0] == SHARE and their_moves[0] == SHARE:
                return SHARE
            elif my_moves[0] == SHARE and their_moves[0] == KEEP:
                return KEEP
            elif my_moves[0] == KEEP and their_moves[0] == SHARE:
                return KEEP
            else:
                return SHARE
        if len(my_moves) == 2:
            if my_moves[0] == my_moves[1] == KEEP:
                return KEEP
            elif my_moves[0] == my_moves[1] == SHARE:
                return SHARE
            else:
                return KEEP if self.rng.random() < 0.5 else SHARE

        # For subsequent rounds, default to Tit for Tat strategy
        if their_moves[-1] == SHARE:
            return SHARE
        else:
            return KEEP
