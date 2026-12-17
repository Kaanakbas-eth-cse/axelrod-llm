from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # Simple strategy: start with SHARE and then alternate
        if len(my_moves) % 2 == 0:
            return SHARE
        else:
            return KEEP
