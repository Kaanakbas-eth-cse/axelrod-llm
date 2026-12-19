from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        num_coops = sum(1 for _ in history if _ == Action.C)

        # Cooperate more often when more cooperative interactions have occurred
        if num_coops > len(history) // 2:
            return Action.C

        # Defect when the other player has defected more than cooperation
        if sum(1 for _ in history if _ == Action.D) > num_coops:
            return Action.D

        # Use randomness when there's no clear advantage to cooperate or defect
        return Action(int(self._random.random() < 0.5))
