from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # If this is the first move, start by sharing
        if not their_moves:
            return SHARE
        
        # Otherwise, follow Tit for Tat with a small probability of random choice
        if self.rng.random() < 0.05:  # 5% chance to randomize
            return self.rng.choice([SHARE, KEEP])
        else:
            return their_moves[-1]  # Mirror the last move of the opponent
