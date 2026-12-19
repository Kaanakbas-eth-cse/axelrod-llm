import axelrod
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.prob_defect = 0.05  # Small probability of random defection

    def strategy(self, opponent):
        if not self.history:  # First move: always cooperate
            return axelrod.Action.C
        if opponent.history[-1] == axelrod.Action.D:
            # Opponent defected last time, so we defect with some probability
            if self._random.random() < self.prob_defect:
                return axelrod.Action.D
            else:
                return axelrod.Action.D
        else:
            # Opponent cooperated last time, so we cooperate
            return axelrod.Action.C
