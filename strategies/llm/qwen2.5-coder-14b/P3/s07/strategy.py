import random

class LLMStrategy:
    def __init__(self):
        self.history = []
        self.opponent_history = []

    def strategy(self, opponent):
        self.opponent_history = opponent.history.copy()
        if len(self.opponent_history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        else:
            # Calculate the ratio of cooperation in the opponent's history
            coop_ratio = sum(1 for action in self.opponent_history if action == axelrod.Action.C) / len(self.opponent_history)
            # Introduce a random error with probability 0.05
            if self._random.random() < 0.05:
                return axelrod.Action.D if self.opponent_history[-1] == axelrod.Action.C else axelrod.Action.C
            # Cooperate if the opponent's cooperation ratio is above a threshold
            if coop_ratio > 0.5:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
