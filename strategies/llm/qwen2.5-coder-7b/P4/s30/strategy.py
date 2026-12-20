from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()
        self.last_choice = None

    def decide(self, my_moves, their_moves):
        if not my_moves:
            self.last_choice = SHARE
        else:
            if self.rng.random() < 0.1:  # 10% chance to randomize
                self.last_choice = SHARE if self.last_choice == KEEP else KEEP
            else:
                self.last_choice = KEEP if my_moves[-1] == KEEP else SHARE
        return self.last_choice
