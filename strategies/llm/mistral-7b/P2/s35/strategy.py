from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM"
    description = "Strictly cooperates for the first 100 rounds, then adapts to the opponent."

    def strategy(self, opponent):
        if len(self.history) < 200:
            return Action.C
        else:
            # Calculate the cooperative rate of the opponent
            cooperative_rate = sum(action == Action.C for action in opponent.history[-100:]) / 100

            # If the opponent has cooperated more than 60% of the time, cooperate
            # If not, defect
            return Action.C if cooperative_rate > 0.6 else Action.D
