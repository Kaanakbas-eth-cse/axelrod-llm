import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    def __init__(self):
        super().__init__()
        self.aggressive = False

    def strategy(self, opponent):
        if not self.history:  # First move
            return axl.Action.C
        elif len(self.history) == 1:  # Second move, copy opponent's first action
            return opponent.history[0]
        else:
            if not self.aggressive:
                return opponent.history[-1]
            else:
                return axl.Action.C if random.random() < 0.5 else axl.Action.D

    def reset(self):
        super().reset()
        self.aggressive = False

    def receive_opponent_history(self, opponent_history):
        if self.history and opponent_history:
            if opponent_history.count(axl.Action.D) > opponent_history.count(axl.Action.C):
                self.aggressive = True
