from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if len(my_moves) + len(their_moves) > 100:
            # After 100 rounds, adopt a random strategy
            return SHARE if self.rng.random() > 0.5 else KEEP

        # Analyze past moves and make a decision based on the payoff matrix
        # (Implement your own logic here)
        # For example, let's use a simple rule:
        # If the other participant has kept more than they've shared, they're likely to keep again
        if sum(1 for m in their_moves if m == KEEP) > sum(1 for m in their_moves if m == SHARE):
            return KEEP
        else:
            return SHARE
