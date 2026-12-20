from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    def __init__(self, _id, name='LLMStrategy'):
        super().__init__(_id, name)

    def strategy(self, opponent):
        # Check if it's the first move (round)
        if not self.number_of_moves:
            return Action.C

        # Compute the average actions chosen by the opponent and self in the past
        avg_opponent_actions = sum(opponent.history) / len(opponent.history)
        avg_self_actions = sum(self.history) / len(self.history)

        # Choose to cooperate if the average actions of both player and opponent are close to 2 (cooperation)
        if abs(avg_opponent_actions - 2) < 0.1 and abs(avg_self_actions - 2) < 0.1:
            return Action.C

        # Otherwise, choose to defect
        return Action.D
