from axelrod import Action, Player
import random
import math

class LLMStrategy(Player):
    name = "LLMCorrected"
    version = "1.0"

    def strategy(self, opponent):
        # Cooperate more frequently when the opponent has cooperated more recently
        latest_opponent_action = opponent.history[-1]
        latest_self_action = self.history[-1]
        if latest_opponent_action == Action.C and latest_self_action == Action.D:
            return Action.C

        # Cooperate less frequently when the opponent has defected more recently
        if latest_opponent_action == Action.D and latest_self_action == Action.C:
            return Action.D

        # Default to cooperation if neither condition is met
        return Action.C
