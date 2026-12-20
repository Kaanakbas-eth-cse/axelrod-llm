import axelrod
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.last_opponent_action = None

    def strategy(self, opponent):
        if self.history:
            last_action = self.history[-1]
            if last_action == axelrod.Action.C:
                return axelrod.Action.C
            else:
                return last_action
        else:
            return axelrod.Action.C

    def knownavit(self, opponent):
        self.last_opponent_action = opponent.history[-1] if opponent.history else None
        self.opponent_history = opponent.history
