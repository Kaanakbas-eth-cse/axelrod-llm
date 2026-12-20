from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        # Cooperate for the first 40 rounds, then switch to responding to opponent's recent actions
        if sum(len(self.history) > i for i in range(40)) == 40:
            # If the opponent has cooperated more than defected in the last 100 rounds, cooperate
            if sum(1 for a in opponent.history[-100:] if a == Action.C) > sum(1 for a in opponent.history[-100:] if a == Action.D):
                return Action.C
            # Otherwise, defect
            else:
                return Action.D
        # In the first 40 rounds, always cooperate
        else:
            return Action.C
