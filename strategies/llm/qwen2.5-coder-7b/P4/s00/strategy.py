from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) < 20:  # Initial exploration phase
            return random.choice([SHARE, KEEP])
        else:
            # Analyze opponent's past moves
            keep_count = their_moves.count(KEEP)
            share_count = their_moves.count(SHARE)
            if keep_count > share_count:
                return KEEP  # If opponent keeps more, keep
            else:
                return SHARE  # If opponent shares more, share
