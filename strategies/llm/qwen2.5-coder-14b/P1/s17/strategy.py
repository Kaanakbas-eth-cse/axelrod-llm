import random

class LLMStrategy:
    def __init__(self):
        self.history = []

    def strategy(self, opponent):
        if not opponent.history:
            return random.choice([axelrod.Action.C, axelrod.Action.D])
        else:
            return opponent.history[-1]
