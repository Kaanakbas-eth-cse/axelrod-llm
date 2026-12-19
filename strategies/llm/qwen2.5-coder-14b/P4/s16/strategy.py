from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not their_moves:  # If there are no previous moves, start by sharing
            return SHARE
        else:  # Otherwise, mirror the opponent's last move
            return their_moves[-1]
