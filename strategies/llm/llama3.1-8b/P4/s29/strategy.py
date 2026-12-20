from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # Calculate the score for each choice type
        share_score = my_moves.count(SHARE)
        keep_score = my_moves.count(KEEP)

        # If there are no past choices, make a random decision
        if share_score + keep_score == 0:
            return SHARE if self.rng.random() < 0.5 else KEEP

        # If they have kept more often, decide to share
        if their_moves.count(KEEP) > their_moves.count(SHARE):
            return SHARE

        # If they have shared more often, decide to keep
        if their_moves.count(SHARE) > their_moves.count(KEEP):
            return KEEP

        # If the score is tied, decide based on your own past choices
        if share_score == keep_score:
            return SHARE if my_moves.count(SHARE) > my_moves.count(KEEP) else KEEP

        # If all else fails, keep
        return KEEP
