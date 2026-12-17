from exchange import Trader, SHARE, KEEP
import random
import math

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves:  # no past moves, initial decision
            return SHARE

        my_shares = [m for m, t in zip(my_moves, their_moves) if m == SHARE]
        my_keeps = [m for m, t in zip(my_moves, their_moves) if m == KEEP]
        their_shares = [t for m, t in zip(my_moves, their_moves) if m == SHARE]
        their_keeps = [t for m, t in zip(my_moves, their_moves) if m == KEEP]

        # if I have kept more often than shared, and they have shared more often than kept
        if len(my_keeps) > len(my_shares) and len(their_shares) > len(their_keeps):
            return KEEP
        else:
            return SHARE
