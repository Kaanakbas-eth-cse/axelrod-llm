from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # Initial strategy: start by sharing
        if not my_moves:
            return SHARE
        
        # Calculate the ratio of shares to keeps from the opponent
        share_count = their_moves.count(SHARE)
        keep_count = their_moves.count(KEEP)
        if keep_count == 0:
            share_ratio = 1.0
        else:
            share_ratio = share_count / keep_count
        
        # If the opponent shares more than they keep, share; otherwise, keep
        if share_ratio > 1:
            return SHARE
        else:
            # Introduce a small randomness to avoid predictability
            if self.rng.random() < 0.8:
                return KEEP
            else:
                return SHARE
