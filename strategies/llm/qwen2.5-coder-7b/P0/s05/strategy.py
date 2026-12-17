import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axl.Action.C  # Always cooperate on the first move
        if len(opponent.history) == 0:
            return axl.Action.C  # Always cooperate on the first move

        # Simple cycle-breaking strategy
        if opponent.history[-1] == axl.Action.D and self.history[-1] == axl.Action.C:
            return axl.Action.D  # Defect to exploit the opponent's last D

        # If opponent has been cooperating, continue to cooperate
        if opponent.history[-1] == axl.Action.C:
            return axl.Action.C

        # Randomly choose to defect with a probability of 1/4
        if self._random.random() < 0.25:
            return axl.Action.D
        else:
            return axl.Action.C
