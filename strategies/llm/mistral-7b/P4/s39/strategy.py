from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.moves_history = []
        self.opponent_moves_history = []

    def decide(self, my_moves, their_moves):
        self.moves_history += my_moves
        self.opponent_moves_history += their_moves

        if len(self.moves_history) >= 200:
            self.moves_history = self.moves_history[-200:]
            self.opponent_moves_history = self.opponent_moves_history[-200:]

        self_shares = sum([1 for move in self.moves_history if move == SHARE])
        opponent_shares = sum([1 for move in self.opponent_moves_history if move == SHARE])

        if self_shares > opponent_shares:
            return KEEP
        elif self_shares < opponent_shares:
            return SHARE
        else:
            # If both have equal number of shares, decide randomly
            if self.rng.random() > 0.5:
                return KEEP
            else:
                return SHARE
