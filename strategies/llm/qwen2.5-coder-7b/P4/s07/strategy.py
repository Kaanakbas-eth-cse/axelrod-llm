from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) < 2:
            return random.choice([SHARE, KEEP])  # Initial random choice
        elif my_moves[-1] == KEEP and their_moves[-1] == KEEP:
            return random.choice([SHARE, KEEP])  # Return to random if both kept
        else:
            return their_moves[-1]  # Tit-for-tat
