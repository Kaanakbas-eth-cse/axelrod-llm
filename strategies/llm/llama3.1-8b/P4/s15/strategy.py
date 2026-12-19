from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves:  # if no moves made yet, always share
            return SHARE

        # calculate average payoff from share vs. keep
        share_payoff = 0
        keep_payoff = 0
        for i in range(len(my_moves)):
            if my_moves[i] == SHARE and their_moves[i] == SHARE:
                share_payoff += 6
            elif my_moves[i] == SHARE and their_moves[i] == KEEP:
                share_payoff -= 10
            elif my_moves[i] == KEEP and their_moves[i] == SHARE:
                keep_payoff += 10
            elif my_moves[i] == KEEP and their_moves[i] == KEEP:
                keep_payoff += 2

        # update averages
        avg_share_payoff = share_payoff / len(my_moves)
        avg_keep_payoff = keep_payoff / len(my_moves)

        # with small probability, try a random move
        if random.random() < 0.1:
            return random.choice([SHARE, KEEP])

        # choose share if expected payoff is higher
        return SHARE if avg_share_payoff > avg_keep_payoff else KEEP
