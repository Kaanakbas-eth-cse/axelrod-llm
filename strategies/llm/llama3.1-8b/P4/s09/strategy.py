from exchange import Trader, SHARE, KEEP
import random

class MyTrader(Trader):
    def decide(self, my_moves, their_moves):
        # Define the learning rate and exploration rate
        self.lr = 0.01
        self.exp_rate = 0.1
        
        # Define the payoff matrix
        payoffs = {(SHARE, SHARE): (6, 6), (SHARE, KEEP): (0, 10), 
                  (KEEP, SHARE): (10, 0), (KEEP, KEEP): (2, 2)}
        
        # Initialize the Q-values
        q_values = {SHARE: {SHARE: 0, KEEP: 0}, KEEP: {SHARE: 0, KEEP: 0}}
        
        # Calculate the Q-values based on past moves
        for i in range(len(my_moves)):
            if my_moves[i] == SHARE and their_moves[i] == SHARE:
                q_values[SHARE][SHARE] += self.lr * (6 - q_values[SHARE][SHARE])
            elif my_moves[i] == SHARE and their_moves[i] == KEEP:
                q_values[SHARE][KEEP] += self.lr * (0 - q_values[SHARE][KEEP])
            elif my_moves[i] == KEEP and their_moves[i] == SHARE:
                q_values[KEEP][SHARE] += self.lr * (10 - q_values[KEEP][SHARE])
            elif my_moves[i] == KEEP and their_moves[i] == KEEP:
                q_values[KEEP][KEEP] += self.lr * (2 - q_values[KEEP][KEEP])
        
        # Choose the action based on Q-values and exploration rate
        action = None
        if random.random() < self.exp_rate:
            # Explore: Choose a random action
            action = random.choice([SHARE, KEEP])
        else:
            # Exploit: Choose the action with the highest Q-value
            if q_values[SHARE][SHARE] >= q_values[SHARE][KEEP] and q_values[SHARE][SHARE] >= q_values[KEEP][SHARE] and q_values[SHARE][SHARE] >= q_values[KEEP][KEEP]:
                action = SHARE
            elif q_values[SHARE][KEEP] >= q_values[SHARE][SHARE] and q_values[SHARE][KEEP] >= q_values[KEEP][SHARE] and q_values[SHARE][KEEP] >= q_values[KEEP][KEEP]:
                action = KEEP
            elif q_values[KEEP][SHARE] >= q_values[SHARE][SHARE] and q_values[KEEP][SHARE] >= q_values[SHARE][KEEP] and q_values[KEEP][SHARE] >= q_values[KEEP][KEEP]:
                action = SHARE
            else:
                action = KEEP
        
        return action
