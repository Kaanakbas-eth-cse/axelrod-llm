from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # If there are no moves, start with a shared move to encourage cooperation
        if not their_moves:
            return SHARE
        
        # Calculate the percentage of shared moves by the opponent
        share_ratio = their_moves.count(SHARE) / len(their_moves)
        
        # Use a threshold to decide the next move
        if share_ratio > 0.5:
            # If the opponent shares more than 50% of the time, share to maximize mutual benefit
            return SHARE
        else:
            # Otherwise, keep to avoid exploitation
            return KEEP
