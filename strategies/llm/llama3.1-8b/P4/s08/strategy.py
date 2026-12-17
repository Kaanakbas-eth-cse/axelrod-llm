from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves:
            return SHARE
        if not their_moves:
            return SHARE
        n = len(my_moves)
        recent_my = my_moves[-1]
        recent_their = their_moves[-1]
        if recent_my == SHARE and recent_their == SHARE:
            return SHARE
        elif recent_my == SHARE and recent_their == KEEP:
            return SHARE
        elif recent_my == KEEP and recent_their == SHARE:
            return KEEP
        elif recent_my == KEEP and recent_their == KEEP:
            return KEEP
        else:
            return SHARE if self.rng.random() < 0.3 else KEEP
