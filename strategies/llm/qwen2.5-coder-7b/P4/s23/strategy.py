from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
    
    def decide(self, my_moves, their_moves):
        if not my_moves:  # If it's the first round, share
            return SHARE
        else:
            # Example strategy: share if the opponent shared the last time, keep otherwise
            if their_moves[-1] == SHARE:
                return SHARE
            else:
                return KEEP
