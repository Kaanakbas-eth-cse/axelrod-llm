from exchange import Trader, SHARE, KEEP
import random as rng

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # Cooperate with history: keep sharing if the last move was sharing
        if my_moves and my_moves[-1] == SHARE and their_moves[-1] == SHARE:
            return SHARE
        else:
            # Otherwise, random choice to avoid being predictable
            return SHARE if rng.random() < 0.5 else KEEP
