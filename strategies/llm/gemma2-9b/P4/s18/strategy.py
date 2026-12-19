from exchange import Trader, SHARE, KEEP;

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(their_moves) == 0:
            return SHARE
        if self.rng.random() < 0.95:
            return their_moves[-1]
        else:
            return KEEP
