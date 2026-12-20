from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    def __init__(self, id):
        super().__init__(id)

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        if history_length > 200:
            history_length = 200

        my_coop_count = sum(action == Action.C for action in self.history[-history_length:])
        opponent_coop_count = sum(action == Action.C for action in opponent.history[-history_length:])

        if my_coop_count > opponent_coop_count:
            return Action.D

        if my_coop_count < opponent_coop_count:
            return Action.C

        return Action(math.floor(self._random.random()))  # Random choice if both players cooperated equally often
