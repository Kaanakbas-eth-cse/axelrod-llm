from exchange import Trader, SHARE, KEEP;

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(their_moves) == 0:
            return SHARE
        
        num_shares = sum([1 for move in their_moves if move == SHARE])
        
        if num_shares / len(their_moves) > 0.8:
            return SHARE
        else:
            return KEEP
