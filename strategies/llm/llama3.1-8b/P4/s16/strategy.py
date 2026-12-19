from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.last_my_choice = SHARE
        self.last_their_choice = SHARE
        self.last_switched = False

    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0:
            return SHARE  # First move, always share

        my_last_move = my_moves[-1]
        their_last_move = their_moves[-1]

        if their_last_move != my_last_move and random.random() < 0.9:
            # Opponent switched, we switch with high probability
            self.last_my_choice = KEEP if my_last_move == SHARE else SHARE
            self.last_switched = True
        elif self.last_switched and random.random() < 0.5:
            # After an opponent switch, we sometimes switch back
            self.last_switched = False
            self.last_my_choice = KEEP if my_last_move == SHARE else SHARE
        else:
            # Default to Tit-for-Tat behavior
            self.last_my_choice = their_last_move

        return self.last_my_choice
