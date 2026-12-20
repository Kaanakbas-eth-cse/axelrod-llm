from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()
        self.total_games = 0
        self.games_against_self = 0

    def decide(self, my_moves, their_moves):
        self.total_games += 1

        if any(my_move == KEEP for my_move in my_moves) or any(their_move == KEEP for their_move in their_moves):
            # If the opponent has ever kept before, or if we have ever kept, we keep
            return KEEP

        if self.games_against_self > math.ceil(self.total_games * 0.9):
            # If we've played more than 90% of the games against ourselves, we start sharing
            self.games_against_self = 0
            return SHARE

        # Otherwise, we switch strategies based on a 50/50 chance
        if self.rng.random() < 0.5:
            return SHARE
        else:
            return KEEP
