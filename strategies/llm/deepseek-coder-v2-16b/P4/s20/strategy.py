from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def __init__(self):
        super().__init__()
        self.rng = random.Random(42)  # Seed the random number generator for reproducibility

    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE  # Cooperate in the first round

        # Calculate the average score of the last 10 rounds
        last_rounds = min(10, len(my_moves))
        my_score = sum(my_moves[-last_rounds:]) * 6
        their_score = sum(their_moves[-last_rounds:]) * 6

        if my_score > their_score:
            return SHARE  # Cooperate if you are doing better
        elif my_score < their_score:
            return KEEP  # Defect if you are doing worse
        else:
            if self.rng.random() < 0.5:  # 50% chance to cooperate if scores are equal
                return SHARE
            else:
                return KEEP
