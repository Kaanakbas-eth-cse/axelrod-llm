from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        # Maintain variables for the number of cooperative and defective actions
        self.coop_actions, self.defect_actions = 0, 0

        # Decide action based on opponent's history and every 100 moves, introduce randomness
        for i, action in enumerate(self.history):
            if action == Action.C and self.history[-i - 1] == Action.C:
                self.coop_actions += 1
            elif action == Action.D and self.history[-i - 1] == Action.D:
                self.defect_actions += 1
            if i % 100 == 0 and self._random.random() < 0.1:
                # Randomly defect on every 100th move
                return Action.D

        # Feldman-Hastie model for tit-for-tat adaptation
        if self.coop_actions > self.defect_actions:
            return Action.C
        elif self.coop_actions <= self.defect_actions:
            return Action.D
