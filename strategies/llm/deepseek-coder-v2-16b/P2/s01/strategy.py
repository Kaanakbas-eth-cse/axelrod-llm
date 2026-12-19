import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        if len(self.history) < 5:
            return axelrod.Action.C if self._random.random() < 0.1 else axelrod.Action.D
        if len(self.history) >= 5:
            opponent_defect_ratio = sum(opponent.history) / len(opponent.history)
            if opponent_defect_ratio > 0.5:
                return axelrod.Action.D
            else:
                return axelrod.Action.C
