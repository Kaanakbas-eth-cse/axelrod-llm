from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        share_count = their_moves.count(SHARE)
        return SHARE if share_count > len(their_moves) / 2 else KEEP
