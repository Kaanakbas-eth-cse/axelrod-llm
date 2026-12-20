from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):

    def __init__(self, id, name="LLMStrategy"):
        super().__init__(id, name)

    def strategy(self, opponent):
        # history length is always even due to the first action being self.action
        history_length = len(self.history)

        if history_length <= 1:
            return Action.C

        # Count cooperative actions from both players
        self_cooperative = sum([1 for action in self.history[-2:] if action == Action.C])
        opponent_cooperative = sum([1 for action in opponent.history[-2:] if action == Action.C])

        # Probability of cooperating, favoring cooperation
        cooperate_probability = (self_cooperative + opponent_cooperative) / history_length

        # Use a random value to make a decision based on the probability
        random_value = self._random.random()
        if random_value < cooperate_probability:
            return Action.C
        else:
            return Action.D
