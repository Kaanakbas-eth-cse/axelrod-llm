from axelrod import Player, Action
import random

class LLMStrategy(Player):
    def __init__(self):
        self.last_action = Action.C
        super().__init__()

    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return Action.C
        else:
            return Action(opponent.history[-1])
