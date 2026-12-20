from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if not my_moves:
            return SHARE

        my_beneficial = sum(1 for i in range(len(my_moves)) if (my_moves[i] == SHARE and their_moves[i] == SHARE) or (my_moves[i] == KEEP and their_moves[i] == KEEP))
        my_beneficial_percentage = my_beneficial / len(my_moves)

        all_beneficial = sum(1 for i in range(len(my_moves)) if (my_moves[i] == SHARE and their_moves[i] == SHARE) or (my_moves[i] == KEEP and their_moves[i] == KEEP))
        all_beneficial_percentage = all_beneficial / len(my_moves)

        if my_beneficial_percentage < all_beneficial_percentage:
            return KEEP if self.rng.random() < 0.6 else SHARE
        else:
            return SHARE if self.rng.random() < 0.6 else KEEP
