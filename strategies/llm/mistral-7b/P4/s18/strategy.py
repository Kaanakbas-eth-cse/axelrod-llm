from exchange import Trader, SHARE, KEEP
from random import randint, Random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = Random()
        self.rng.seed(hash((self.__class__.__name__, id(self))))

    def decide(self, my_moves, their_moves):
        average_score = (sum(my_moves) + sum(their_moves)) / len(my_moves)

        if average_score > 12 or (average_score > 10 and self.rng.random() < 0.5):
            return KEEP
        else:
            return SHARE
