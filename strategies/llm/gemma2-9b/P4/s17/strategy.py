from exchange import Trader, SHARE, KEEP;
import math
class MyTrader(Trader):
  def decide(self, my_moves, their_moves):
    if len(their_moves) == 0:
      return SHARE
    average_their_moves = sum(their_moves) / len(their_moves)
    if average_their_moves > 0.5:
      return KEEP
    else:
      return SHARE
