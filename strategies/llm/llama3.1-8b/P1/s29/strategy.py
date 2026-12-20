import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        my_history = self.history[-2:]
        opponent_history = opponent.history[-2:]

        # Cooperate if opponent has cooperated in the past 2 rounds
        if opponent_history == ['C', 'C']:
            return ax.Action.C

        # Cooperate with probability proportional to the number of past rounds the opponent has cooperated
        coop_prob = (opponent_history.count('C') + 1) / (len(opponent_history) + 1)
        if self._random.random() < coop_prob:
            return ax.Action.C

        # Otherwise, defect
        return ax.Action.D
