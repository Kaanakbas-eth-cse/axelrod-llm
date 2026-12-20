from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):

    def __init__(self, identifier=None):
        super().__init__(identifier)

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))

        if history_length < 100:
            return self._random.random() < 0.5 and Action.C or Action.D

        cooperation_frequency = sum([1 for action in self.history[-100:] if action == Action.C]) / 100
        opponent_cooperation_frequency = sum([1 for action in opponent.history[-100:] if action == Action.C]) / 100

        if cooperation_frequency > opponent_cooperation_frequency:
            return Action.D
        elif cooperation_frequency < opponent_cooperation_frequency:
            return Action.C
        else:
            return self._random.random() < 0.5 and Action.C or Action.D
