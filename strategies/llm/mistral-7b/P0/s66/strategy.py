from axelrod import Player, Action
from math import inf
import random

class LLMStrategy(Player):
    def __init__(self, id, name='LLM Strategy'):
        super().__init__(id, name)

    def strategy(self, opponent):
        if self.number_of_rounds < 200:  # only start cooperating after the first 200 rounds
            return Action.C

        # calculate average history of opponent's actions
        avg_opponent_actions = sum(opponent.history[-200:]) / 200

        # if the opponent cooperates more than 40% of the time, cooperate; otherwise defect
        if avg_opponent_actions >= 0.4:
            return Action.C
        else:
            return Action.D
