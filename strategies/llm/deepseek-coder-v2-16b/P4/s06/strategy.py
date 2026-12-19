from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self, seed=None):
        super().__init__()
        self.rng = random.Random(seed)

    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE  # Start by sharing if no history
        my_last_move = my_moves[-1]
        their_last_move = their_moves[-1]
        if my_last_move == SHARE and their_last_move == SHARE:
            return SHARE  # Cooperate if both shared last round
        if my_last_move == SHARE and their_last_move == KEEP:
            return KEEP   # Defect if they kept last round
        if my_last_move == KEEP and their_last_move == SHARE:
            return KEEP   # Defect if you kept last round
        if my_last_move == KEEP and their_last_move == KEEP:
            if self.rng.random() < 0.5:  # Randomly choose to cooperate or defect
                return SHARE
            else:
                return KEEP
