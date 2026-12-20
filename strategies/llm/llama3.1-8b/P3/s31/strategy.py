import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Compute the number of rounds in which the opponent defected while the player cooperated
        my_defections = len([a for a in opponent.history if a == ax.D and self.history[-len(opponent.history):].count(ax.C) > 0])
        
        # Compute the number of rounds in which the player cooperated while the opponent defected
        their_defections = len([a for a in self.history if a == ax.C and [o for o in opponent.history if o == ax.D].count(o) > 0])
        
        # Compute the proportion of rounds in which the opponent defected
        opponent_defection_rate = my_defections / (my_defections + 1) if my_defections > 0 else 0
        
        # If the player has made more than 4 errors, always defect
        if self.history.count(ax.D) > 4:
            return ax.D
        
        # If the opponent has defected twice in a row, always defect
        if my_defections > 1:
            return ax.D
        
        # If the player has cooperated three times in a row, always cooperate
        if self.history.count(ax.C) > 2:
            return ax.C
        
        # If the opponent has defected three times in a row, always cooperate
        if their_defections > 2:
            return ax.C
        
        # If the opponent has defected, cooperate with a probability of 0.4
        if opponent_defection_rate > 0.4:
            return ax.C if random.random() < 0.4 else ax.D
        
        # Cooperate with a probability of 0.5
        return ax.C if random.random() < 0.5 else ax.D
