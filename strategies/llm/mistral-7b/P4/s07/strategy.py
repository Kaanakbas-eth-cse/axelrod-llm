from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()

    def decide(self, my_moves, their_moves):
        if len(my_moves) > 0 and len(their_moves) > 0:
            frequency_my_share = sum([1 for move in my_moves if move == SHARE]) / len(my_moves)
            frequency_their_share = sum([1 for move in their_moves if move == SHARE]) / len(their_moves)

            if frequency_my_share > 0.6 and frequency_their_share > 0.6:
                return SHARE
            elif frequency_my_share > 0.6:
                return KEEP
            elif frequency_their_share > 0.6:
                return SHARE
            else:
                return self.rng.random() > 0.5 and KEEP or SHARE
        else:
            return KEEP
