# This strategy uses a mix of tit-for-tat and exploration to balance cooperation and exploitation.
# It starts with sharing and then mirrors the opponent's last move, unless a random chance
# dictates a deviation to explore different outcomes.

from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0:  # First move is always to share
            return SHARE
        else:
            # Randomly decide whether to follow the tit-for-tat strategy or explore
            if self.rng.random() < 0.1:  # 10% chance to explore
                return SHARE if their_moves[-1] == KEEP else KEEP
            else:
                return their_moves[-1]  # Otherwise, mirror the opponent's last move
