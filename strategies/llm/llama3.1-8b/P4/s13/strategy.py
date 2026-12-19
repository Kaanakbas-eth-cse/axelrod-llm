from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        n_rounds = len(my_moves)
        if n_rounds < 3:  # initial rounds, explore
            return SHARE if self.rng.random() < 0.5 else KEEP
        elif n_rounds % 10 == 0:  # every 10 rounds, keep
            return KEEP
        else:  # try to defect
            return SHARE if all(m == KEEP for m in my_moves[-3:]) else KEEP
