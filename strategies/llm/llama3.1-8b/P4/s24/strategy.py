from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) < 2 or len(their_moves) < 2:
            # If not enough past moves, choose randomly
            return SHARE if random.random() < 0.5 else KEEP

        my_last, their_last = my_moves[-1], their_moves[-1]
        their_prev = their_moves[-2] if len(their_moves) > 1 else None

        if (my_last == SHARE and their_last == SHARE and
            (their_prev is None or their_prev == SHARE)):
            # If other player has deviated from best response, punish
            return KEEP
        else:
            return SHARE
