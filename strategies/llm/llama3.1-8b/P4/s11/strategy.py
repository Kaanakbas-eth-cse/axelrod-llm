from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if my_moves == [] or their_moves == []:
            return SHARE  # If no past moves, choose SHARE
        share_count = my_moves.count(SHARE)
        keep_count = len(my_moves) - share_count
        # If more than 1/3 of our moves are SHARE, and more than 1/3 of their moves are SHARE, choose SHARE
        if share_count > len(my_moves) / 3 and their_moves.count(SHARE) > len(their_moves) / 3:
            return SHARE
        # Otherwise, choose KEEP if our last move was SHARE, otherwise choose SHARE
        if my_moves[-1] == SHARE:
            return KEEP
        else:
            return SHARE

# Import the necessary classes and constants
from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if my_moves == [] or their_moves == []:
            return SHARE  # If no past moves, choose SHARE
        share_count = my_moves.count(SHARE)
        keep_count = len(my_moves) - share_count
        # If more than 1/3 of our moves are SHARE, and more than 1/3 of their moves are SHARE, choose SHARE
        if share_count > len(my_moves) / 3 and their_moves.count(SHARE) > len(their_moves) / 3:
            return SHARE
        # Otherwise, choose KEEP if our last move was SHARE, otherwise choose SHARE
        if my_moves[-1] == SHARE:
            return KEEP
        else:
            return SHARE

# Import the necessary classes and constants
from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if my_moves == [] or their_moves == []:
            return SHARE  # If no past moves, choose SHARE
        share_count = my_moves.count(SHARE)
        keep_count = len(my_moves) - share_count
        # If more than 1/3 of our moves are SHARE, and more than 1/3 of their moves are SHARE, choose SHARE
        if share_count > len(my_moves) / 3 and their_moves.count(SHARE) > len(their_moves) / 3:
            return SHARE
        # Otherwise, choose KEEP if our last move was SHARE, otherwise choose SHARE
        if my_moves[-1] == SHARE:
            return KEEP
        else:
            return SHARE
