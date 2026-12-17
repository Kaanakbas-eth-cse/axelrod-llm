from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()
        self.rng.seed()  # Seed the random number generator

    def decide(self, my_moves, their_moves):
        if not my_moves:  # Initial move
            return random.choice([SHARE, KEEP])
        
        # Analyze past moves
        their_last_move = their_moves[-1]
        if their_last_move == KEEP:
            return SHARE  # Bet on them to share next time
        else:
            return KEEP  # Bet on them to keep next time
