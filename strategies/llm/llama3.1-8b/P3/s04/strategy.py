import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Check if this is the first round
        if not self.history:
            # Start by cooperating with a small chance to defect
            return ax.Action.C if random.random() < 0.1 else ax.Action.D
        
        # Check if there are enough rounds to have a reliable estimate of
        # the opponent's behavior
        if len(opponent.history) < 20:
            # If not, just cooperate
            return ax.Action.C
        
        # Estimate the opponent's probability of cooperation by
        # calculating the ratio of cooperate actions
        cooperation_estimate = opponent.history.count(ax.Action.C) / len(opponent.history)
        
        # If the opponent cooperates more than 60% of the time, cooperate
        # back; otherwise, defect
        return ax.Action.C if cooperation_estimate > 0.6 else ax.Action.D
        
        # Account for the possibility of a mistake in the opponent's action
        if random.random() < 0.05:
            return ax.Action.D if self.strategy(opponent) == ax.Action.C else ax.Action.C
