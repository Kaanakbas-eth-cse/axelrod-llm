from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if len(my_moves) > 0 and len(their_moves) > 0:
            recent_my_move = my_moves[-1]
            recent_their_move = their_moves[-1]

            if recent_my_move == SHARE and recent_their_move == SHARE:
                # Prefer mutual SHARE over mutual KEEP
                payoff = 6
            elif recent_my_move == KEEP and recent_their_move == SHARE:
                # Take advantage of opponents who SHARE after KEEP
                payoff = 10
            elif recent_my_move == SHARE and recent_their_move == KEEP:
                # Avoid being taken advantage of after SHARE
                payoff = 0
            elif recent_my_move == KEEP and recent_their_move == KEEP:
                # Randomize between mutual KEEP and mutual SHARE
                payoff = 2 + 4 * self.rng.random()
            else:
                # An error should not occur, but if it does, default to mutual SHARE
                payoff = 6

            return SHARE if payoff >= 5 else KEEP
        else:
            # If no past choices, default to random SHARE or KEEP
            return SHARE if self.rng.random() > 0.5 else KEEP
