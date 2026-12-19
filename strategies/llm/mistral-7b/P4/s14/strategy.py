from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):
    def __init__(self, seed=None):
        self.rng = random.Random(seed) if seed else random.Random()

    def decide(self, my_moves, their_moves):
        scores = [0, 0]
        for i in range(len(my_moves) if len(my_moves) > 50 else 50):
            m_last = my_moves[i] if len(my_moves) > i else SHARE
            t_last = their_moves[i] if len(their_moves) > i else KEEP
            scores[m_last] += {SHARE: 6, KEEP: 2}[m_last]
            scores[t_last] += {SHARE: 0, KEEP: 10}[t_last]

        if self.rng.random() < scores[KEEP] / (scores[KEEP] + scores[SHARE]):
            return KEEP
        else:
            return SHARE
