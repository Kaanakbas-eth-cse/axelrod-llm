from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # If the history is too short, make a random decision
        if len(my_moves) < 5:
            return SHARE if self.rng.random() < 0.5 else KEEP
        
        # Count the number of times SHARE was chosen
        share_count = my_moves.count(SHARE)
        
        # If the other player has not chosen SHARE enough times, choose KEEP
        if share_count < 3:
            return KEEP
        
        # Otherwise, choose SHARE
        return SHARE
