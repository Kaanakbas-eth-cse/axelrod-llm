from exchange import Trader, SHARE, KEEP
import random
import math

class MyTrader(Trader):
 def decide(self, my_moves, their_moves):
 if not my_moves or not their_moves:
 return KEEP  # If there are no past moves, default to KEEP

 recent_moves = my_moves[-10:] + their_moves[-10:]  # Take the last 10 moves from both
 share_count = sum([1 for move in recent_moves if move == SHARE])

 if share_count >= 8:  # If the majority of recent moves were SHARE
 return SHARE
 elif math.isclose(sum([1 - self.rng.random() for move in recent_moves]) / len(recent_moves), 0.5, abs_tol=0.05):
 return SHARE  # If the average choice is roughly equal to random, default to SHARE
 else:
 return KEEP
