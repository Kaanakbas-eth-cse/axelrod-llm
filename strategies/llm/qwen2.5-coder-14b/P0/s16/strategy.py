import random
from axelrod import Player, Action

class LLMStrategy(Player):
    def strategy(self, opponent):
        # Start by cooperating
        if not opponent.history:
            return Action.C
        
        # Mirror the opponent's last move with a small probability to defect
        if self._random.random() < 0.05:
            return Action.D
        else:
            return opponent.history[-1]
