from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # Initialize variables
        if not their_moves:
            return random.choice([SHARE, KEEP])
        
        # Count the frequency of each strategy by the opponent
        share_count = their_moves.count(SHARE)
        keep_count = their_moves.count(KEEP)
        
        # Determine the most frequent strategy
        if share_count > keep_count:
            best_response = SHARE
        else:
            best_response = KEEP
        
        # Randomly decide with a small probability to imitate randomly
        if self.rng.random() < 0.1:
            return random.choice([SHARE, KEEP])
        
        return best_response
