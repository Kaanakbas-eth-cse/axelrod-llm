from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.last_choice = None

    def decide(self, my_moves, their_moves):
        if self.last_choice is None or self.rng.random() < 0.5:
            self.last_choice = SHARE if self.last_choice != SHARE else KEEP
        return self.last_choice
