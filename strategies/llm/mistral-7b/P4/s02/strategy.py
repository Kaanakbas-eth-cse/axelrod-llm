from exchange import Trader, SHARE, KEEP
from random import seed, randint, random
import math

class MyTrader(Trader):
    def __init__(self, seed=1):
        Trader.__init__(self)
        seed(seed)

    def decide(self, my_moves, their_moves):
        shares = my_moves.count(SHARE)
        keeps = my_moves.count(KEEP)
        opponent_shares = their_moves.count(SHARE)
        opponent_keeps = their_moves.count(KEEP)

        if shares > keeps and opponent_shares <= opponent_keeps:
            return SHARE
        elif keeps > shares and opponent_keeps <= opponent_shares:
            return KEEP
        elif shares == keeps and opponent_shares == opponent_keeps:
            return SHARE if random() < 0.5 else KEEP
        else:
            return SHARE
