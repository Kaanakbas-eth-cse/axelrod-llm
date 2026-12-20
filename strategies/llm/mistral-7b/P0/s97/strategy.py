from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        n_coop = len([a for a in history if a == Action.C])

        # Cooperate more often if the other player has cooperated more often
        if n_coop > len(history) // 2:
            return Action.C

        # If the number of cooperations is close to the average, defect with a probability of 0.5
        elif n_coop == math.floor(len(history) / 2):
            if self._random.random() < 0.5:
                return Action.C
            else:
                return Action.D

        # Defect if the other player has not cooperated more often
        else:
            return Action.D
