from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM Strategy"

    def strategy(self, opponent):
        history = self.history + opponent.history
        actions = [action for round_actions in history for action in round_actions]
        n_c = sum(1 for action in actions if action == Action.C)
        n_d = sum(1 for action in actions if action == Action.D)

        # Cooperate if majority of previous actions were cooperative, defect otherwise
        if n_c > n_d:
            return Action.C
        else:
            return Action.D
