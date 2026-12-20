from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):
    """
    LLMStrategy: a simple strategy that uses a mix of cooperation and defection
    based on the number of previous defections seen.
    """

    def __init__(self, id, name='LLM', version='0.1'):
        super().__init__(id, name, version)
        self.past_defections = 0

    def strategy(self, opponent):
        """
        Choose action C or D based on the history of past actions.
        """
        past_opponent_defections = sum(1 for action in opponent.history if action == Action.D)
        self.past_defections = self.past_defections if self.past_defections > past_opponent_defections else past_opponent_defections

        if self.number_of_rounds < 200 and self._random.random() < 0.25:
            # randomly choose action C in the beginning
            return Action.C
        elif self.past_defections > 50:
            # choose action D if the opponent has defected too many times
            return Action.D
        elif self._random.random() < math.exp((self.past_defections - len(opponent.history) / 2) / 10):
            # choose action D if the opponent has defected more recently
            return Action.D
        else:
            # otherwise choose action C
            return Action.C
