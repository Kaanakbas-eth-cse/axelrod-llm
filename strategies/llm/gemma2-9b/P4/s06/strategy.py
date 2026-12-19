from exchange import Trader, SHARE, KEEP;
class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(their_moves) == 0:
            return SHARE
        return SHARE if their_moves[-1] == SHARE else KEEP
