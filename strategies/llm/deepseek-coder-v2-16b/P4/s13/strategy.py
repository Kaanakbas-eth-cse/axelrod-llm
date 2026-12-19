from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        # If it's the first round, choose SHARE
        if not my_moves:
            return SHARE
        
        # If it's not the first round, choose SHARE if the average payoff for SHARE is higher than KEEP
        avg_payoff_share = sum([6 if m == SHARE else 0 for m in their_moves]) / len(their_moves)
        avg_payoff_keep = sum([2 if m == SHARE else 2 for m in their_moves]) / len(their_moves)
        
        if avg_payoff_share > avg_payoff_keep:
            return SHARE
        else:
            return KEEP
