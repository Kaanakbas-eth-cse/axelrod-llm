from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random

    def decide(self, my_moves, their_moves):
        if len(my_moves) > 0:  # check if there's at least one move
            last_my_move = my_moves[-1]
            last_their_move = their_moves[-1]
            if last_their_move == SHARE and last_my_move == SHARE:
                return SHARE  # Tit-for-Tat: mirror their previous move
            elif last_their_move == KEEP and last_my_move == SHARE:
                return SHARE  # Defect when they kept, but still cooperate
            elif last_their_move == SHARE and last_my_move == KEEP:
                return KEEP  # Cooperate when they shared, and they defected
            else:
                return SHARE if self.rng.random() < 0.7 else KEEP  # Random choice with 70% prob.
        else:
            return SHARE  # Initialize with a cooperative move
