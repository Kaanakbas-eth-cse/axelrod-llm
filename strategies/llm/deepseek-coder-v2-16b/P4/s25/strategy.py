from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # If this is the first round or the other player has always chosen SHARE
        if not my_moves or all(move == SHARE for move in their_moves):
            return SHARE
        # If the other player has chosen SHARE on the previous round, choose SHARE
        elif their_moves[-1] == SHARE:
            return SHARE
        # If the other player has chosen KEEP on the previous round, choose SHARE if the random number is less than 0.5
        elif their_moves[-1] == KEEP:
            return SHARE if self.rng.random() < 0.5 else KEEP
