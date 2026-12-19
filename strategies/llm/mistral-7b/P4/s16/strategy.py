from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self, name):
        super().__init__(name)
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        my_average = sum(my_moves)/len(my_moves) if len(my_moves) > 0 else 0
        their_average = sum(their_moves)/len(their_moves) if len(their_moves) > 0 else 0

        if my_average >= 0.6 and their_average >= 0.6:
            return SHARE
        elif my_average >= 0.6:
            return KEEP
        elif their_average >= 0.6:
            return SHARE
        else:
            if self.rng.random() < 0.2:
                return SHARE
            else:
                return KEEP
