from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves:
            return SHARE
        
        # Use Tit for Tat strategy with a small probability of random choice to avoid getting trapped
        if their_moves[-1] == SHARE:
            return SHARE
        else:
            # 1% chance to randomly choose to share, otherwise keep
            if self.rng.random() < 0.01:
                return SHARE
            else:
                return KEEP
