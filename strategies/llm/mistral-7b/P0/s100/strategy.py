from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def __init__(self, name="LLMStrategy", id=0):
        super().__init__(name, id)

    def strategy(self, opponent):
        # Consider the number of cooperative moves by both players
        self_coop, opp_coop = sum([1 if action == Action.C else 0 for action in self.history[-200:]]), sum([1 if action == Action.C else 0 for action in opponent.history[-200:]])

        # Cooperate more often if both players have cooperated more frequently
        if self_coop > opp_coop:
            return Action.C

        # Defect more often if both players have defected more frequently
        if self_coop < opp_coop:
            return Action.D

        # Randomly choose between cooperate and defect if the frequency is equal
        if self._random.random() < 0.5:
            return Action.C
        else:
            return Action.D
