from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) < 2:  # First two moves are arbitrary
            return random.choice([SHARE, KEEP])
        elif my_moves[-1] == their_moves[-1]:  # If last move was the same
            return my_moves[-1]
        else:
            # With some probability, forgive previous defector
            if random.random() < 0.1 and their_moves[-1] == KEEP and my_moves[-1] == SHARE:
                return SHARE
            # Otherwise, imitate previous move
            else:
                return my_moves[-2]
