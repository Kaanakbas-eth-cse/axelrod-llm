import random
from axelrod import Action, Player

class LLMStrategy(Player):
    def strategy(self, opponent):
        my_history = self.history[len(opponent.history):len(opponent.history)+1]
        if not my_history:
            return Action.C
        if opponent.history and opponent.history[-1] == Action.D:
            return Action.C
        elif self._random.random() < 0.75:
            return Action.D
        else:
            return Action.C
