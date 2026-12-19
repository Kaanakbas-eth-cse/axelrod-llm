from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()  # Initialize the random number generator
        self.rng.seed()  # Seed the random number generator with the current time

    def decide(self, my_moves, their_moves):
        if not my_moves:  # If it's the first move, share
            return SHARE
        
        # Calculate the probability of sharing based on the opponent's previous move
        if their_moves[-1] == SHARE:
            probability = 0.9
        else:
            probability = 0.1
        
        if self.rng.random() < probability:
            return SHARE
        else:
            return KEEP
