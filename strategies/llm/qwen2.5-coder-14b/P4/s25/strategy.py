from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(their_moves) == 0:
            # Start with a random choice to avoid predictable patterns
            return self.rng.choice([SHARE, KEEP])
        
        # Calculate the ratio of SHARE to KEEP from the opponent's past moves
        share_count = their_moves.count(SHARE)
        keep_count = their_moves.count(KEEP)
        if keep_count == 0:
            share_ratio = 1.0
        else:
            share_ratio = share_count / keep_count
        
        # Decide based on the share ratio and a random threshold
        if share_ratio > 2.0 and self.rng.random() < 0.8:
            return SHARE
        else:
            return KEEP
