import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if random.random() < 0.25:  # Randomly cooperate with probability 0.25
            return ax.Action.C
        else:
            if len(opponent.history) > 10 and ax.Action.C in opponent.history[-10:-1]:
                # If opponent has cooperated in the last 10 rounds, cooperate back
                return ax.Action.C
            else:
                return ax.Action.D
