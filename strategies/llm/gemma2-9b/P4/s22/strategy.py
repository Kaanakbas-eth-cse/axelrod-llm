from exchange import Trader, SHARE, KEEP
import math

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) < 10:  
            return SHARE 
        defection_prob = 0.1 + 0.9 * (1 - math.exp(-0.05 * len(my_moves)))
        return SHARE if self.rng.random() < (1 - defection_prob) else KEEP
