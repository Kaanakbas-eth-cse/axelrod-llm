from axelrod import Action, Player
import math, random

class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return Action.C
        previous_action = self.history[-1]
        if previous_action == Action.C and opponent.history[-1] == Action.C:
            return Action.C
        elif previous_action == Action.D and opponent.history[-1] == Action.D:
            return Action.D
        else:
            return Action.D if self._random.random() < 0.1 else Action.C
