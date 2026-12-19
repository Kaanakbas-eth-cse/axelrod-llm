from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # Decide based on the number of times SHARE has been chosen recently
        recent_shares = sum(1 for _ in reversed(my_moves) if _ == SHARE)

        # Decide to SHARE more often when the other party has mostly KEEPed
        if len(their_moves) > len(my_moves):
            recent_keeps = sum(1 for _ in reversed(their_moves) if _ == KEEP)
        else:
            recent_keeps = sum(1 for _ in reversed(my_moves) if _ == KEEP)

        # Choose to SHARE more often if we have SHAREd more recently
        # and if the other party has mostly KEEPed
        if recent_shares > recent_keeps:
            return SHARE
        else:
            return KEEP
