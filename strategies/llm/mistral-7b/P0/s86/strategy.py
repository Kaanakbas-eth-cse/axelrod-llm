from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        # In every round, randomly choose between cooperate and defect
        if random.random() < 0.5:
            return Action.C
        else:
            return Action.D
