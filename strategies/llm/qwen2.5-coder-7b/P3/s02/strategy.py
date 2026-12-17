import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    name = "LLM Strategy"
    classifier = {
        'memory_depth': 10,
        'stochastic': True,
        'makes_use_of': set(),
        'long_run_time': False,
        'used_for': ['iterated Prisoner\'s Dilemma', 'cooperation']
    }

    def __init__(self):
        super().__init__()
        self.grim_trigger = True
        self.grim_threshold = 10
        self.random_threshold = 0.1
        self.flipping_probability = 0.05

    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C

        last_opponent_action = opponent.history[-1]
        last_my_action = self.history[-1]

        if self.grim_trigger and last_opponent_action == axelrod.Action.D:
            self.grim_trigger = False
            self.grim_threshold = min(len(self.history), 100)
            self.random_threshold = 0.5

        if self.grim_trigger:
            return last_opponent_action

        # Handle the flipping probability
        if self._random.random() < self.flipping_probability:
            if last_my_action == axelrod.Action.C:
                return axelrod.Action.D
            else:
                return axelrod.Action.C

        # Random action based on threshold
        if self._random.random() < self.random_threshold:
            return self._random.choice([axelrod.Action.C, axelrod.Action.D])

        return last_opponent_action
