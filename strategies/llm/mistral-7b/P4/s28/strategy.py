from exchange import Trader, SHARE, KEEP
import math
import random
import copy

class MyTrader(Trader):

    def __init__(self, rng):
        self.rng = rng
        self.moves = []
        self.count_share = 0
        self.count_keep = 0

    def decide(self, my_moves, their_moves):
        self.moves += my_moves
        self.moves += their_moves

        self.count_share = sum(1 for move in self.moves if move == SHARE)
        self.count_keep = sum(1 for move in self.moves if move == KEEP)

        if self.count_keep > self.count_share and self.count_keep > len(self.moves) // 2:
            return KEEP
        elif len(self.moves) > 0:
            last_move = self.moves[-1]
            if last_move == SHARE:
                return KEEP
        return SHARE
