from exchange import Trader, SHARE, KEEP, random

class MyTrader(Trader):
    def __init__(self, id, rng):
        super().__init__(id)
        self.rng = rng

    def decide(self, my_moves, their_moves):
        if sum(my_moves) > sum(their_moves):
            return SHARE if self.rng.random() > 0.5 else KEEP
        elif sum(my_moves) < sum(their_moves):
            return SHARE if self.rng.random() < 0.5 else KEEP
        else:
            return SHARE
