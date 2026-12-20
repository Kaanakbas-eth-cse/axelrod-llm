from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.shared_count = 0
        self.keep_count = 0
        self.total_rounds = 0

    def decide(self, my_moves, their_moves):
        self.total_rounds += 1
        if len(their_moves) > 0:
            if their_moves[-1] == SHARE:
                self.shared_count += 1
            elif their_moves[-1] == KEEP:
                self.keep_count += 1
        
        if self.shared_count / self.total_rounds > 0.5:
            return SHARE
        elif self.keep_count / self.total_rounds > 0.5:
            return KEEP
        else:
            return SHARE if self.rng.random() < 0.5 else KEEP
