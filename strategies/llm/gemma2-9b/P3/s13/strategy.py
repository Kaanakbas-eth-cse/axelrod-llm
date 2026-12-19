from axelrod import Action, Player, Strategy
import math
import random

class LLMStrategy(Strategy):
    def __init__(self):
        super().__init__()  

    def strategy(self, opponent):
        if len(self.history) == 0:
            return Action.C
        previous_opponent_action = opponent.history[-1]
        if previous_opponent_action == Action.C:
            return Action.C
        else:
            return Action.D
