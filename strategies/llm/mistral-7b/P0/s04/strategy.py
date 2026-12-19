from axelrod import Action, Player
import math, random

class LLMStrategy(Player):
    name = "LLM"

    def strategy(self, opponent):
        # Cooperate if opponent has cooperated more than they have defected
        # and the number of past interactions is greater than a threshold
        if sum(1 for action in reversed(opponent.history) if action == Action.C) > sum(1 for action in reversed(opponent.history) if action == Action.D) and len(opponent.history) > 50:
            return Action.C
        else:
            # Otherwise, defect
            return Action.D
