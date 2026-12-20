import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        last_my_action = self.history[-1] if self.history else ax.Action.C
        last_opponent_action = opponent.history[-1] if opponent.history else ax.Action.C

        if self._random.random() < 0.05:
            return ax.Action.flip(last_my_action)

        if last_my_action == last_opponent_action:
            return last_my_action
        else:
            return ax.Action.flip(last_my_action)
