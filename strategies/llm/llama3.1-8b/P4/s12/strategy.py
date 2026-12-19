from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE  # initial move
        if my_moves[-1] == KEEP and their_moves[-1] == KEEP:
            return SHARE  # Tit-for-Tat
        elif my_moves[-1] != their_moves[-1]:
            return SHARE  # return to cooperation
        else:
            if self.rng.random() < 0.1:
                return SHARE if their_moves[-1] == SHARE else KEEP  # occasional exploration
            return KEEP  # keep punishing
