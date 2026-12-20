from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random()
        self.last_choice = KEEP
        self.cooperate_count = 0
        self.opponent_cooperate_count = 0

    def decide(self, my_moves, their_moves):
        if not my_moves:  # Initial round, start with a random choice
            self.last_choice = self.rng.choice([SHARE, KEEP])
            return self.last_choice

        # Update counts based on opponent's last move
        if their_moves[-1] == SHARE:
            self.opponent_cooperate_count += 1
        else:
            self.opponent_cooperate_count = 0

        # Decide based on the opponent's cooperation pattern
        if self.opponent_cooperate_count > 3:
            self.last_choice = SHARE  # Exploit by keeping
        else:
            self.last_choice = self.rng.choice([SHARE, KEEP])  # Explore

        return self.last_choice
