from exchange import Trader, SHARE, KEEP;

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0 or len(their_moves) == 0:
            return SHARE
        if their_moves[-1] == SHARE:
            return SHARE
        else:
            return KEEP if self.rng.random() < 0.1 else SHARE
