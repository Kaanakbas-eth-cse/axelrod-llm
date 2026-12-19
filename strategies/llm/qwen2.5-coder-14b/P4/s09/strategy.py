from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self, *args, **kwargs):
        super(MyTrader, self).__init__(*args, **kwargs)
        self.round_number = 0

    def decide(self, my_moves, their_moves):
        self.round_number += 1
        # Calculate the probability of sharing based on the round number
        # Start with a high probability of sharing and decrease it over time
        probability_of_sharing = 1 - (self.round_number / 200.0)
        
        # Use a random number to decide whether to share or keep
        if self.rng.random() < probability_of_sharing:
            return SHARE
        else:
            return KEEP
