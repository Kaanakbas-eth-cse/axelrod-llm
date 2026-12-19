from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        my_choices, opponent_choices = self.history, opponent.history
        self_cooperate, opponent_cooperate = sum([1 for action in my_choices if action == Action.C]), sum([1 for action in opponent_choices if action == Action.C])
        response = Action.C

        if self_cooperate > 120 and opponent_cooperate > 120:  # If both players have cooperated majority of the time, continue cooperation
            response = Action.C
        elif self_cooperate < 80 or opponent_cooperate < 80:  # If both players have defected majority of the time, start defection
            response = Action.D
        else:  # If one player has cooperated majority of the time and the other hasn't, mimic the opponent's actions
            response = opponent_cooperate > self_cooperate and Action.C or Action.D

        return response
