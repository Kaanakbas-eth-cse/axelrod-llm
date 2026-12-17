from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE  # If no previous moves, share
        my_share = my_moves.count(SHARE)
        their_share = their_moves.count(SHARE)
        if my_share > their_share and self.rng.random() < 0.5:  # If I share more than the other, share with 50% chance
            return SHARE
        elif their_share > my_share:  # If the other shares more, keep
            return KEEP
        else:  # If we share equally, keep with 50% chance
            return KEEP if self.rng.random() < 0.5 else SHARE
