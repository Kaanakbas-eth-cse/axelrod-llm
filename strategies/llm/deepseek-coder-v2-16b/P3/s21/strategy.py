import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If this is the first round or the opponent defected against us, cooperate
        if not self.history or opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.C
        # Otherwise, if we have not yet defected in retaliation, defect
        elif len(self.retaliate_history) < self.retaliate_rounds:
            return axelrod.Action.D
        # Otherwise, cooperate
        else:
            return axelrod.Action.C

    def __init__(self):
        super().__init__()
        self.retaliate_rounds = 3  # Number of rounds to defect in retaliation
        self.retaliate_history = []  # History of rounds where we defected

    def reset(self):
        super().reset()
        self.retaliate_history = []

    def seed(self, value):
        super().seed(value)
        self.reset()
