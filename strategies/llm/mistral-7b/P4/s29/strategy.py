from exchange import Trader, SHARE, KEEP, RandomTrader

class MyTrader(RandomTrader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) > 0 and len(their_moves) > 0:
            if sum(my_moves[-10:] == SHARE) > sum(their_moves[-10:] == SHARE):
                return SHARE
        return self.rng.random() > 0.85 ? SHARE : KEEP
