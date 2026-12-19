from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.rng.seed(self.id)  # Ensure reproducibility based on the trader's ID

    def decide(self, my_moves, their_moves):
        if not their_moves:
            return SHARE  # Start by sharing
        if their_moves[-1] == SHARE:
            if self.rng.random() < 0.1:  # 10% chance to defect randomly
                return KEEP
            else:
                return SHARE
        else:
            return KEEP  # Retaliate with KEEP if the other player defects
