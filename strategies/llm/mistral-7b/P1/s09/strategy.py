from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM_Corrected"
    version = "1.0"

    def strategy(self, opponent):
        # Determine the average actions of self and opponent in the last 10 rounds
        avg_self = sum(self.history[-10:]) / 10 if len(self.history) > 10 else 0
        avg_opponent = sum(opponent.history[-10:]) / 10 if len(opponent.history) > 10 else 0

        # Cooperate if average actions of both players are close to 2 (cooperate), otherwise defect
        if math.fabs(avg_self - 2) < 0.1 and math.fabs(avg_opponent - 2) < 0.1:
            return Action.C
        else:
            return Action.D
