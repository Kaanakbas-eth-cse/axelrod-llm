from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not their_moves:  # If it's the first round
            return SHARE
        if their_moves[-1] == KEEP:  # If the opponent defected in the last round
            return KEEP
        return SHARE  # Otherwise, keep sharing
