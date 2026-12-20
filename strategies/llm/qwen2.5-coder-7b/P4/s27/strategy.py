from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        self.rng = random.Random()
        self.share_probability = 0.5
        self.minimum_share_probability = 0.1
        self.maximum_share_probability = 0.9
        self.adjustment_rate = 0.1

    def decide(self, my_moves, their_moves):
        if len(my_moves) == 0:
            return self.rng.choice([SHARE, KEEP])

        if self.rng.random() < self.share_probability:
            my_choice = SHARE
        else:
            my_choice = KEEP

        if len(my_moves) >= 10 and self.rng.random() < 0.05:
            their_last_choice = their_moves[-1]
            if their_last_choice == SHARE:
                self.share_probability += self.adjustment_rate
            else:
                self.share_probability -= self.adjustment_rate

            self.share_probability = max(self.minimum_share_probability, min(self.maximum_share_probability, self.share_probability))

        return my_choice
