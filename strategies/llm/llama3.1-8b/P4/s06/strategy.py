from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(their_moves) == 0:  # if no past moves
            return SHARE  # start with share to be cooperative
        else:
            my_shares = my_moves.count(SHARE)
            their_shares = their_moves.count(SHARE)
            if their_shares / (my_shares + their_shares) > 0.5:
                # if they share more than half the time, be more cooperative
                return SHARE if self.rng.random() < 0.8 else KEEP
            else:
                # otherwise, defect more often
                return SHARE if self.rng.random() < 0.4 else KEEP
