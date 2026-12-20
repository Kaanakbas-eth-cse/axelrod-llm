from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        rounds_played = len(self.history) // 2

        # Cooperate in the beginning to build trust
        if rounds_played < 100:
            return Action.C

        # Defect if the opponent has defected more than cooperated
        if self.history.count(Action.D) > self.history.count(Action.C):
            return Action.D

        # Cooperate otherwise
        return Action.C
