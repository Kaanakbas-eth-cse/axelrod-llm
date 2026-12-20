from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # Start by sharing
        if not their_moves:
            return SHARE
        
        # Mirror the other player's last move
        last_move = their_moves[-1]
        
        # Small probability to randomly keep to avoid exploitation
        if self.rng.random() < 0.05:
            return KEEP
        
        return last_move
