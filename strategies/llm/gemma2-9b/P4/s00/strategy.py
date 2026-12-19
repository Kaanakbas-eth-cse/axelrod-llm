from exchange import Trader, SHARE, KEEP
class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if their_moves[-5:] .count(KEEP) > 2:
            return KEEP
        else:
            return SHARE
