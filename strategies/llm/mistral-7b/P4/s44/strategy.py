from exchange import Trader, SHARE, KEEP
import math
import random
import string

class MyTrader(Trader):

    def __init__(self):
        self.rng = random.Random()
        self.strategy_id = ''.join(random.choice(string.ascii_uppercase + string.digits, 5))
        super().__init__()

    def decide(self, my_moves, their_moves):
        if self.strategy_id in my_moves or self.strategy_id in their_moves:
            return KEEP
        elif my_moves[-1] == their_moves[-1] == SHARE:
            return SHARE
        else:
            # Randomly choose between sharing and keeping with a slight bias towards sharing
            if self.rng.random() > 0.3:
                return SHARE
            else:
                return KEEP
