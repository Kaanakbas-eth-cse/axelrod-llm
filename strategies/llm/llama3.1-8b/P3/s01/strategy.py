import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        self.last_opponent_action = ax.Action.C
        if len(opponent.history) == 0:
            return ax.Action.C
        else:
            if random.random() < 0.05:
                self.last_opponent_action = ax.Action.C if self.last_opponent_action == ax.Action.D else ax.Action.D
            if opponent.history[-1] == ax.Action.C:
                return ax.Action.C
            else:
                return ax.Action.D if random.random() < 0.05 else self.last_opponent_action
