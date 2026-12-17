from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves:
            return SHARE  # initialize with SHARE
        
        if self.rng.random() < 0.1:  # occasionally change strategy
            return KEEP if random.choice([SHARE, KEEP]) == SHARE else KEEP
        
        # count the last three moves of the other player
        their_last_three = their_moves[-3:]
        
        if len(their_last_three) == 3 and their_last_three[0] == KEEP and their_last_three[1] == SHARE and their_last_three[2] == SHARE:
            # punish free-riding
            return KEEP
        else:
            # try to build cooperation
            return SHARE
