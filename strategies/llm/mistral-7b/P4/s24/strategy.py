from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()
        self.score = 0

    def decide(self, my_moves, their_moves):
        # Calculate the average choice of both players
        avg_my_choice = sum(my_moves)/len(my_moves) if my_moves else 0
        avg_their_choice = sum(their_moves)/len(their_moves) if their_moves else 0

        # Make a random decision based on the average choices
        decision = self.rng.random()
        if decision < 0.25:
            return SHARE if avg_my_choice > avg_their_choice else KEEP
        elif decision < 0.5:
            return SHARE if avg_my_choice < avg_their_choice else KEEP
        elif decision < 0.75:
            return SHARE if avg_my_choice > 0.5 else SHARE if avg_their_choice < 0.5 else KEEP
        else:
            return SHARE
