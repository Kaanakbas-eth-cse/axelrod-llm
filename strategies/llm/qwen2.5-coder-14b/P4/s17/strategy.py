from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not their_moves:  # If this is the first move, share
            return SHARE
        else:
            return their_moves[-1]  # Otherwise, mirror the opponent's last move
