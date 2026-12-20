from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        # Cooperate for the first 100 rounds, then defect if the opponent has defected more than cooperated
        if self.round_num <= 100:
            return Action.C
        else:
            cooperated, defected = 0, 0
            for action in self.history:
                if action == Action.C:
                    cooperated += 1
                elif action == Action.D:
                    defected += 1
            if defected > cooperated:
                return Action.D
        # If the opponent has not defected more than cooperated, continue cooperating
        return Action.C
