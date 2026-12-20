from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def __init__(self, identifier=None, name='LLM Strategy', **kwargs):
        super().__init__(identifier=identifier, name=name, **kwargs)

    def strategy(self, opponent):
        # To keep the strategy simple, we'll consider only the most recent 100 moves
        my_moves = self.history[-100:]
        opponent_moves = opponent.history[-100:]

        # If the opponent has cooperated more times than defected, choose to cooperate
        if sum(opponent_moves == Action.C) > sum(opponent_moves == Action.D):
            return Action.C

        # Otherwise, choose to defect
        return Action.D
