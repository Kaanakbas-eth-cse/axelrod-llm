from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def __init__(self, rng):
        self.rng = rng

    def decide(self, my_moves, their_moves):
        # Calculate average choices of self and opponent over the last 10 moves
        self_average = sum(my_moves[-10:]) / 10 if my_moves else 0
        other_average = sum(their_moves[-10:]) / 10 if their_moves else 0

        # Choose SHARE if average choices of self and opponent are similar
        # and KEEP otherwise
        return SHARE if math.isclose(self_average, other_average, abs_tol=0.5) else KEEP
