from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves:  # first round
            return SHARE
        my_last_move = my_moves[-1]
        their_last_move = their_moves[-1]
        if self.rng.random() < 0.2:
            # 20% chance to switch
            return KEEP if my_last_move == SHARE else SHARE
        else:
            # mirror opponent's last move
            return SHARE if their_last_move == SHARE else KEEP
