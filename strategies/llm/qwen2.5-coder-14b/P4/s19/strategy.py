from exchange import Trader, SHARE, KEEP

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # If there are no previous moves, start by sharing
        if not their_moves:
            return SHARE
        
        # Check the opponent's last move
        last_move = their_moves[-1]
        
        # If the opponent has shared in the past, continue sharing
        if last_move == SHARE:
            return SHARE
        
        # If the opponent has defected, defect in return
        elif last_move == KEEP:
            return KEEP
