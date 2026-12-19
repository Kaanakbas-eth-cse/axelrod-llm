from exchange import Trader, SHARE, KEEP
from random import Random

class MyTrader(Trader):
 def __init__(self):
 self.rng = Random()

 def decide(self, my_moves, their_moves):
 total_my_choices = len(my_moves)
 total_their_choices = len(their_moves)

 if total_my_choices == 0 or total_their_choices == 0:
 return self.rng.choice([SHARE, KEEP])

 # Calculate the proportion of SHARE and KEEP choices made by self and the other
 my_share_proportion = sum([1 for move in my_moves if move == SHARE]) / total_my_choices
 their_share_proportion = sum([1 for move in their_moves if move == SHARE]) / total_their_choices

 # If both players have chosen SHARE most of the time, return SHARE
 if my_share_proportion >= 0.6 and their_share_proportion >= 0.6:
 return SHARE

 # If both players have chosen KEEP most of the time, return KEEP
 if my_share_proportion <= 0.4 and their_share_proportion <= 0.4:
 return KEEP

 # Otherwise, choose randomly
 return self.rng.choice([SHARE, KEEP])
