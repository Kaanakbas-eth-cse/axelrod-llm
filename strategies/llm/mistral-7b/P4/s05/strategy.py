from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        total_my_shares = len([1 for move in my_moves if move == SHARE])
        total_their_shares = len([1 for move in their_moves if move == SHARE])

        # Favor sharing when the opponent has shared more and when the game is younger
        if total_their_shares > total_my_shares and math.floor(self.rng.random()) < 200 - len(my_moves):
            return SHARE

        # Otherwise, favor keeping to benefit from the opponent's shares
        return KEEP
