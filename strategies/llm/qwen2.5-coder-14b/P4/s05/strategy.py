from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not their_moves:
            return SHARE
        return their_moves[-1]
