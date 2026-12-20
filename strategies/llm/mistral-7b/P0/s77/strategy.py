from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):

    def __init__(self, detach_agent=False):
        super().__init__(detach_agent=detach_agent)

    def strategy(self, opponent):
        # Randomly cooperate with a probability of 3 / (4 + len(self.history) + len(opponent.history))
        cooperation_probability = 3 / (4 + len(self.history) + len(opponent.history))
        if self._random.random() < cooperation_probability:
            return Action.C
        else:
            return Action.D
