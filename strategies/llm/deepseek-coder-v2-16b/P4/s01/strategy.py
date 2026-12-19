from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.rng.seed(0)  # Seed the random number generator for reproducibility

    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE  # Cooperate in the first round

        # If the opponent has cooperated in the last few rounds, continue cooperating
        if sum(their_moves[-5:]) >= 5:
            return SHARE
        else:
            return SHARE if self.rng.random() < 0.9 else KEEP  # Tit-for-tat with a slight random element
