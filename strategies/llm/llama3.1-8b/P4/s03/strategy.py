from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not their_moves:
            return random.choice([SHARE, KEEP])
        
        share_count = their_moves.count(SHARE)
        keep_count = len(their_moves) - share_count
        
        if share_count > keep_count:
            return SHARE
        elif keep_count > share_count:
            return KEEP
        
        if len(their_moves) < 20:  # initial exploration
            return random.choice([SHARE, KEEP])
        
        # after 20 rounds, tend to keep unless the other player tends to share
        tend_to_keep = self.rng.random() < 0.9
        if tend_to_keep or share_count / len(their_moves) < 0.5:
            return KEEP
        else:
            return SHARE
