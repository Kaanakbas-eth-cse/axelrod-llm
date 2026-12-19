from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        num_coop = sum(1 for action in history if action == Action.C)
        num_opponent_coop = sum(1 for action in opponent.history if action == Action.C)
        num_mistakes = sum(1 for _ in history if random.random() < 0.05)

        if num_mistakes > len(history) // 2:
            return Action.C

        if num_opponent_coop > len(opponent.history) // 2 and num_coop > len(history) // 4:
            return Action.C
        else:
            return Action.D
