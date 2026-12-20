from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if not my_moves or not their_moves:
            return KEEP  # if no past moves, play KEEP in the first round and when encountering a new partner
        else:
            my_avg = sum(my_moves[-100:]) / 100  # average of the last 100 moves
            their_avg = sum(their_moves[-100:]) / 100  # average of the last 100 moves of the other player

            if my_avg > their_avg:
                return SHARE  # if the partner is more likely to SHARE, do the same
            elif my_avg < their_avg:
                return KEEP  # if the partner is more likely to KEEP, do the opposite
            else:
                return SHARE if self.rng.random() < 0.5 else KEEP  # random choice in case of tie
