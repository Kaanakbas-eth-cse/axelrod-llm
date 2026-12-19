from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.rng.seed(0)  # Seed the random number generator for reproducibility

    def decide(self, my_moves, their_moves):
        # Implement a simple tit-for-tat strategy
        if not my_moves or not their_moves:
            return SHARE  # Cooperate in the first round
        last_move = their_moves[-1]
        if last_move == SHARE:
            return SHARE  # If the other player shared last time, share
        else:
            return KEEP  # Otherwise, defect
