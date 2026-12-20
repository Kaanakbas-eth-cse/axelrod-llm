from axelrod import Action, Player, Strategy
import math

class LLMStrategy(Strategy):
    def __init__(self):
        super().__init__()
        self._random = self.seed_random()

    def strategy(self, opponent):
        if len(self.history) == 0:
            return Action.C
        if opponent.history[-1] == Action.C:
            return Action.C
        else:
            return Action.D
