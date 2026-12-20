from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def __init__(self, id):
        super().__init__(id)
        self.payoffs = {
            ('C', 'C'): (3, 3), ('C', 'D'): (0, 5),
            ('D', 'C'): (5, 0), ('D', 'D'): (1, 1)
        }

    def strategy(self, opponent):
        if self.history[-1] == opponent.history[-1]:
            return Action.C

        choices = []
        for action in [Action.C, Action.D]:
            count = sum(1 for move in self.history[-100:] if move == action)
            choices.append((count, action))
        _, chosen_action = max(choices, key=lambda x: x[0])
        if chosen_action == Action.C:
            return Action.D
        return Action.C
