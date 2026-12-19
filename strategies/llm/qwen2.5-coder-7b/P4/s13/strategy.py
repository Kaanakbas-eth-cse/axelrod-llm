from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()  # Seed the random number generator

    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0:
            return self.rng.choice([SHARE, KEEP])  # Random choice for the first move
        else:
            # Simple strategy: copy the opponent's last move
            return their_moves[-1]
