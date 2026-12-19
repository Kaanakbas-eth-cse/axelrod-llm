from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        if len(my_moves) > 0 and len(their_moves) > 0:
            my_last_move = my_moves[-1]
            their_last_move = their_moves[-1]

            # Check if the last moves were both SHARE
            if my_last_move == SHARE and their_last_move == SHARE:
                return SHARE

            # Check if the last moves were both KEEP or one of SHARE and the other KEEP
            if (my_last_move == KEEP and their_last_move == KEEP) or \
               (my_last_move == SHARE and their_last_move == KEEP) or \
               (my_last_move == KEEP and their_last_move == SHARE):
                # Introduce randomness to avoid always choosing KEEP in such situations
                random_number = self.rng.random()
                if random_number > 0.5:
                    return KEEP
                else:
                    return SHARE
        else:
            # If there are no past moves, start randomly
            return self.rng.choice([SHARE, KEEP])
