from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # If there are no previous moves, start by sharing
        if not their_moves:
            return SHARE
        # Otherwise, mimic the last move of the opponent
        return their_moves[-1]
