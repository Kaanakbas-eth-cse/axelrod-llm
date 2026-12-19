from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self, id):
        super().__init__(id)
        self.rng = random.Random(id)  # Seed the random number generator with the trader's ID

    def decide(self, my_moves, their_moves):
        # Start with a strategy of sharing
        if len(my_moves) == 0:
            return SHARE
        
        # If the other player has shared more than kept, keep the resource
        if their_moves.count(SHARE) > their_moves.count(KEEP):
            return KEEP
        
        # If the other player has kept more than shared, share the resource
        if their_moves.count(KEEP) > their_moves.count(SHARE):
            return SHARE
        
        # If the other player has an equal number of shares and keeps, choose randomly
        if their_moves.count(SHARE) == their_moves.count(KEEP):
            return self.rng.choice([SHARE, KEEP])

# This strategy ensures that the trader starts by sharing, then adapts based on the other player's behavior.
# It aims to encourage cooperation by sharing when the other player shares more, and to retaliate by keeping when the other player keeps more.
# In case of equal behavior, it makes a random choice to avoid predictability.
