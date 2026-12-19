from exchange import Trader, SHARE, KEEP;
class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if self.rng.random() < 0.8:
            return SHARE
        else:
            return KEEP
