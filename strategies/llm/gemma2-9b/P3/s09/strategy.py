import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return axelrod.Action.C
        return axelrod.Action(self._random.random() < 0.05) or axelrod.Action.C if opponent.history[-1] == axelrod.Action.C else axelrod.Action.D
