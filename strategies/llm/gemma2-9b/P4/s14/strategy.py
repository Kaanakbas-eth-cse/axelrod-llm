from exchange import Trader, SHARE, KEEP;

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(their_moves) == 0:
            return SHARE
        if their_moves[-1] == SHARE:
            return SHARE
        elif their_moves[-1] == KEEP:
            return KEEP
        else:
            return SHARE if self.rng.random() < 0.1 else KEEP
