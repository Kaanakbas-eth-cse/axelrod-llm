from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not their_moves:
            # If this is the first round, share with a high probability
            return SHARE if random.random() < 0.7 else KEEP
        
        # Count the number of times the opponent shared and kept
        share_count = their_moves.count(SHARE)
        keep_count = their_moves.count(KEEP)
        
        # Calculate the probability of sharing based on the opponent's history
        if share_count > keep_count:
            prob_share = 0.8
        elif keep_count > share_count:
            prob_share = 0.3
        else:
            prob_share = 0.5
        
        # Make the decision based on the probability
        return SHARE if random.random() < prob_share else KEEP
