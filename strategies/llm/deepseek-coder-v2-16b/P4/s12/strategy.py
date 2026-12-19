from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE  # Start with SHARE if it's the first move

        # Count the number of times SHARE and KEEP were chosen
        my_share_count = my_moves.count(SHARE)
        my_keep_count = my_moves.count(KEEP)
        their_share_count = their_moves.count(SHARE)
        their_keep_count = their_moves.count(KEEP)

        # Decide based on the history
        if their_share_count > their_keep_count:
            return SHARE  # Cooperate more often, so keep sharing
        elif their_share_count < their_keep_count:
            return KEEP  # Defect more often, so keep keeping
        else:
            if self.rng.random() < 0.5:  # 50-50 chance for randomness
                return SHARE
            else:
                return KEEP
