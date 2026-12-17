from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.strategy = SHARE  # Simple strategy: always choose SHARE

    def decide(self, my_moves, their_moves):
        return self.strategy
