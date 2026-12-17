from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # Use the last move of the opponent to decide
        if not their_moves:
            return random.choice([SHARE, KEEP])  # First move, random choice
        
        opponent_last_move = their_moves[-1]
        if opponent_last_move == SHARE:
            return KEEP  # If opponent shares, keep
        else:
            return SHARE  # If opponent keeps, share
