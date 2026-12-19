from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def __init__(self, identifier=None, name='LLM Strategy', description='',
                  reputation=0):
        super().__init__(identifier=identifier, name=name, description=description,
                          reputation=reputation)

    def strategy(self, opponent):
        self.history = self.history or []
        opponent_history = opponent.history or []

        # Check if the last 100 actions of both players were cooperative
        if all(action == Action.C for _ in self.history[-100:]) and \
           all(action == Action.C for _ in opponent_history[-100:]):
            # If so, continue cooperating
            return Action.C

        # If not, or if less than 100 actions have been played, defect
        return Action.D
