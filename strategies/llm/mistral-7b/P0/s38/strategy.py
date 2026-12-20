from axelrod import Action, Player
import math, random

class LLMStrategy(Player):

    def __init__(self, id, name='LLM', version='0.1'):
        super().__init__(id, name, version)

    def strategy(self, opponent):
        # Check if the opponent is a copy of your own strategy
        if self.id == opponent.id:
            # Cooperate if both players have cooperated at least 3 times in the last 5 rounds
            if sum(1 for a in self.history[-5:] if a == Action.C) >= 3 and sum(1 for a in opponent.history[-5:] if a == Action.C) >= 3:
                return Action.C
            # Otherwise defect
            else:
                return Action.D
        # If not a copy, cooperate if the opponent has defected more than cooperated in the last 5 rounds
        elif sum(1 for a in opponent.history[-5:] if a == Action.D) > sum(1 for a in opponent.history[-5:] if a == Action.C):
            return Action.C
        # Otherwise defect
        else:
            return Action.D
