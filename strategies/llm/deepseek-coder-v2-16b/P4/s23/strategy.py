from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.history = []

    def decide(self, my_moves, their_moves):
        self.history.extend([my_moves, their_moves])
        if len(my_moves) < 2:
            return SHARE  # Cooperate in the first round
        last_my_move = my_moves[-1]
        last_their_move = their_moves[-1]
        if last_my_move == SHARE and last_their_move == SHARE:
            return SHARE  # Always share if the other has shared last
        if last_my_move == SHARE and last_their_move == KEEP:
            return KEEP   # Always keep if the other has kept last
        if last_my_move == KEEP and last_their_move == SHARE:
            return KEEP   # Always keep if I kept last and they shared
        if last_my_move == KEEP and last_their_move == KEEP:
            if self.rng.random() < 0.3:  # 30% chance to defect if both kept
                return KEEP
        return SHARE  # Default to sharing if none of the above conditions met
