from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        last_200_actions = self.history[-200:]
        opponent_cooperation = sum(1 for action in opponent.history[-200:] if action == Action.C)
        self_cooperation = sum(1 for action in self.history[-200:] if action == Action.C)
        ratio = opponent_cooperation / self_cooperation if self_cooperation != 0 else 0

        # Cooperate more often if the opponent has cooperated more frequently in the last 200 rounds
        if ratio > 0.6:
            return Action.C
        # Otherwise defect to encourage the opponent to cooperate
        else:
            return Action.D
