from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.rng.seed(42)  # Ensure reproducibility

    def decide(self, my_moves, their_moves):
        # Simple strategy: Tit for Tat with a random initial choice
        if len(my_moves) == 0:
            return SHARE if self.rng.random() < 0.5 else KEEP
        else:
            return their_moves[-1]  # Mirror the last move of the opponent
