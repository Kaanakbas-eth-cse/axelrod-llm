from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # Start by always sharing in the first round
        if not my_moves:
            return SHARE
        
        # Otherwise, copy the previous opponent's move
        return their_moves[-1]
