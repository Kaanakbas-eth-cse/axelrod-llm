from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE
        # Calculate the average score for each action
        my_score = sum([6 if x == y else 0 if x == SHARE and y == KEEP else 10 if x == KEEP and y == SHARE else 2 if x == y else 0 for x, y in zip(my_moves, their_moves)]) / len(my_moves)
        their_score = sum([6 if y == x else 0 if y == SHARE and x == KEEP else 10 if y == KEEP and x == SHARE else 2 if y == x else 0 for x, y in zip(my_moves, their_moves)]) / len(their_moves)
        # Decide based on the average score
        if my_score > their_score:
            return SHARE
        else:
            return KEEP
