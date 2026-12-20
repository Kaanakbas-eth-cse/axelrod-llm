from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not their_moves:
            return random.choice([SHARE, KEEP])  # Random start
        share_count = their_moves.count(SHARE)
        keep_count = their_moves.count(KEEP)
        total_moves = share_count + keep_count
        prob_share = share_count / total_moves if total_moves > 0 else 0.5
        if self.rng.random() < prob_share:
            return SHARE
        else:
            return KEEP
