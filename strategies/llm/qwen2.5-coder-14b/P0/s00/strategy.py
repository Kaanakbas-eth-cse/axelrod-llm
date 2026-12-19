# This strategy is based on Tit-for-Tat, a classic approach that starts by cooperating and then mirrors the opponent's previous move.
# It's effective in iterated prisoner's dilemma as it encourages mutual cooperation while deterring defection.
# This version includes elements of forgiveness to occasionally break cycles of defection.

import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start with cooperation
        if not self.history:
            return axelrod.Action.C
        
        # Mirror opponent's last move with a probability of 0.9
        if self._random.random() < 0.9:
            return opponent.history[-1]
        
        # With a small probability, defect to break cycles of mutual cooperation
        return axelrod.Action.D
