from exchange import Trader, SHARE, KEEP
import math
import random

class MyTrader(Trader):

 def __init__(self, id, rng):
 super().__init__(id)
 self.rng = random.Random(id)

 def decide(self, my_moves, their_moves):
 total_moves = len(my_moves) + len(their_moves)

 if total_moves < 200:
 average_my = sum(my_moves) / math.ceil(total_moves / 2)
 average_their = sum(their_moves) / math.ceil(total_moves / 2)

 if average_my >= 90 and average_their >= 90:
 return KEEP
 elif average_my <= 10 and average_their <= 10:
 return SHARE

 return random.Random(self.id).choice([SHARE, KEEP])
