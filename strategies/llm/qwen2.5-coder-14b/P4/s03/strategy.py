from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0:  # First move
            return SHARE
        else:
            return their_moves[-1]  # Mirror the opponent's last move
