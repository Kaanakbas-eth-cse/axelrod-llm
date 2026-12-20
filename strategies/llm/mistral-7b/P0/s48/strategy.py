from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def __init__(self, id):
        super().__init__(id)

    def strategy(self, opponent):
        if len(self.history) < 50:
            return Action.C

        initial_cooperate = 0
        if len(self.history) >= 50 and self.history[-50] == Action.C:
            initial_cooperate = 1

        num_cooperates = sum(action == Action.C for action in self.history[-50:])
        num_defects = len(self.history[-50:]) - num_cooperates

        if opponent.history[-1] == Action.D and num_defects > num_cooperates:
            return Action.D
        if opponent.history[-1] == Action.C and num_defects < num_cooperates:
            return Action.D
        if random.random() < 0.33:
            return Action.D
        if initial_cooperate == 1:
            return Action.C
        return Action.D
