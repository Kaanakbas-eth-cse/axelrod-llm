from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.nice_rounds = 0
        self.nasty_rounds = 0

    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0 or len(their_moves) == 0:
            # If there are no previous moves, just choose SHARE
            return SHARE
        elif my_moves[-1] == SHARE and their_moves[-1] == SHARE:
            # If we shared and they shared, continue sharing
            self.nice_rounds += 1
            return SHARE
        elif my_moves[-1] == SHARE and their_moves[-1] == KEEP:
            # If we shared and they kept, switch to KEEP
            self.nice_rounds = 0
            self.nasty_rounds += 1
            return KEEP
        elif my_moves[-1] == KEEP and their_moves[-1] == SHARE:
            # If we kept and they shared, switch to KEEP
            self.nice_rounds = 0
            self.nasty_rounds += 1
            return KEEP
        else:
            # If we both kept, switch back to sharing
            self.nasty_rounds = 0
            self.nice_rounds += 1
            return SHARE

        # If the other player has been keeping for too many rounds, switch to KEEP
        if self.nasty_rounds > len(my_moves) // 2:
            self.nasty_rounds = 0
            self.nice_rounds = 0
            return KEEP
        # Otherwise, choose SHARE with a small probability
        return SHARE if self.rng.random() < 0.1 else KEEP
