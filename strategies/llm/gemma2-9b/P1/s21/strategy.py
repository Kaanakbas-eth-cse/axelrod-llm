from axelrod import Action, Player, Strategy
import math, random

class LLMStrategy(Strategy):
    def __init__(self):
        super().__init__()
        self._random = random.Random() 

    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return Action.C
        my_last_action = self.history[-1]
        opponent_last_action = opponent.history[-1]
        if my_last_action == Action.C and opponent_last_action == Action.C:
            return Action.C
        elif my_last_action == Action.C and opponent_last_action == Action.D:
            return Action.D
        elif my_last_action == Action.D and opponent_last_action == Action.C:
            return Action.D
        else:
            return Action(self._random.random() < 0.5)
