from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return SHARE  # If either list is empty, err on the side of caution and share

        # Simple tit-for-tat strategy: mirror their moves until they change
        if len(my_moves) == 1:
            return my_moves[-1]

        # If they kept and we shared, punish them
        if my_moves[-1] == SHARE and their_moves[-1] == KEEP:
            return KEEP

        # If they shared and we kept, reward them
        if my_moves[-1] == KEEP and their_moves[-1] == SHARE:
            return SHARE

        # Default to SHARE
        return SHARE
