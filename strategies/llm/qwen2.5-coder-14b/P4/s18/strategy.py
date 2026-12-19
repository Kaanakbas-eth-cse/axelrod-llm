from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0:  # First move, always share
            return SHARE
        else:
            # Mimic the opponent's last move
            last_move = their_moves[-1]
            # Randomly decide to share with a small probability
            if self.rng.random() < 0.05:
                return SHARE
            return last_move
