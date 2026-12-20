from exchange import Trader, SHARE, KEEP
import random
import math

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()
        self.shares_count = 0
        self.rounds_played = 0

    def decide(self, my_moves, their_moves):
        self.rounds_played += 1
        should_share = self.shares_count > self.rounds_played // 4
        choice = SHARE if should_share else KEEP
        self.shares_count += 1 if choice == SHARE else 0
        return choice
