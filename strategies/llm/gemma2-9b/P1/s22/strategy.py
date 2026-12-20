from axelrod import Action, Player
import random

class LLMStrategy(Player):
    def __init__(self):
        super().__init__()
        
    def strategy(self, opponent):
        if len(self.history) == 0:
            return Action.C
        if opponent.history[-1] == Action.C:
            return Action.C
        else:
            return Action.D
