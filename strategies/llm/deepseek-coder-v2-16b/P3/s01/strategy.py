import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Check if flipping occurs
        if self._random.random() < 0.05:
            # Flip the action with a 5% chance
            if self.history[-1] == axelrod.Action.C:
                return axelrod.Action.D if opponent.history[-1] == axelrod.Action.D else axelrod.Action.C
            else:
                return axelrod.Action.C if opponent.history[-1] == axelrod.Action.C else axelrod.Action.D
        else:
            # Use a simple tit-for-tat strategy if no flip occurs
            if opponent.history:
                return opponent.history[-1]
            else:
                return axelrod.Action.C
