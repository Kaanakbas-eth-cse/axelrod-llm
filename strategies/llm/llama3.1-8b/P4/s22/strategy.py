from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves:  # if this is the first round
            return SHARE
        last_my_move = my_moves[-1]
        last_their_move = their_moves[-1]
        if last_their_move == SHARE and last_my_move == SHARE:
            return SHARE
        elif last_their_move == SHARE:
            return random.choice([SHARE, KEEP])
        elif last_my_move == SHARE:
            return KEEP
        else:
            return last_my_move
