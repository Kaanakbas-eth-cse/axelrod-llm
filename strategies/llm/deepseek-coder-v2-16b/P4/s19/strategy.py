from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.rng.seed()  # Seed the random number generator for reproducibility

    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE  # Cooperate on the first move if no history
        if sum(their_moves) > len(their_moves) / 2:
            return SHARE  # Cooperate if the other player has cooperated more than 50% of the time
        else:
            return SHARE if self.rng.random() < 0.1 else KEEP  # Sometimes defect with a small probability
