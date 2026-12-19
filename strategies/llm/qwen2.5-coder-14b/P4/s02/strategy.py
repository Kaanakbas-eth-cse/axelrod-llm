from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # If there are no past moves, start by sharing
        if not my_moves:
            return SHARE
        
        # Calculate the ratio of shares to keeps in their past moves
        their_share_ratio = their_moves.count(SHARE) / len(their_moves) if their_moves else 0
        
        # Randomly decide to share or keep based on a threshold
        if self.rng.random() < their_share_ratio:
            return SHARE
        else:
            return KEEP
