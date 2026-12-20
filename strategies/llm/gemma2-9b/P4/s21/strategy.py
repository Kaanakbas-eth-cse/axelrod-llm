from exchange import Trader, SHARE, KEEP;

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(their_moves) == 0:
            return SHARE
        last_their_move = their_moves[-1]
        if self.rng.random() < 0.01:
            return KEEP if last_their_move == SHARE else SHARE
        return SHARE if last_their_move == SHARE else KEEP
