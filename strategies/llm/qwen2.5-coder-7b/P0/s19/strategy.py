import axelrod as axl
import random

class LLMStrategy(axl.Player):
    name = "Randomized Tit-for-Tat"
    
    def strategy(self, opponent):
        if not self.history:  # First move
            return axl.Action.C
        else:
            # Randomly decide with 5% probability to defect
            if self._random.random() < 0.05:
                return axl.Action.D
            else:
                return opponent.history[-1]  # Otherwise, mimic the opponent
