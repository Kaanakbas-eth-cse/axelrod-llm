import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:  # First move, cooperate
            return axelrod.Action.C
        if len(self.history) < 3:  # First few moves, randomize
            if self._random.random() < 0.5:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:  # After first 3 moves, follow a simple tit-for-tat strategy
            if len(opponent.history) == 0:  # Opponent hasn't done anything yet, cooperate
                return axelrod.Action.C
            if opponent.history[-1] == axelrod.Action.C:  # If opponent cooperated last turn, cooperate
                return axelrod.Action.C
            else:  # If opponent defected last turn, defect
                return axelrod.Action.D
