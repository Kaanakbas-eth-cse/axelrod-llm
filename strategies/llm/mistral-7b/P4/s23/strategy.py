from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        frequency = {SHARE: 0, KEEP: 0}
        for move in my_moves[-100:]:
            frequency[move] += 1
        if sum(frequency.values()) != len(frequency):
            # Not enough data, choose randomly
            return random.choice([SHARE, KEEP])

        # Favor SHARE when the opponent has been keeping more often, and vice versa
        score_share = sum(1 for move in their_moves[-100:] if move == KEEP)
        score_keep = sum(1 for move in their_moves[-100:] if move == SHARE)
        threshold = int(len(their_moves) * 0.75)  # 75% of history
        if score_keep > threshold:
            return KEEP
        elif score_share > threshold:
            return SHARE
        else:
            # Random choice when both strategies are equally frequent
            return random.choice([SHARE, KEEP])
