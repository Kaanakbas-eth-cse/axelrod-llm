from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves:
            # If no previous moves, cooperate
            return SHARE
        last_my_move = my_moves[-1]
        last_their_move = their_moves[-1]
        
        # If we defected last round and they defected, punish them
        if last_my_move == KEEP and last_their_move == KEEP:
            return SHARE
        # If we defected last round and they cooperated, forgive them
        elif last_my_move == KEEP and last_their_move == SHARE:
            if self.rng.random() < 0.2:
                return SHARE
            else:
                return KEEP
        # If we cooperated last round, mimic their previous move
        else:
            if last_their_move == SHARE:
                return SHARE
            else:
                return KEEP
