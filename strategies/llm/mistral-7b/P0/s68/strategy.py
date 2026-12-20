from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    name = "LLM Corrected"

    def strategy(self, opponent):
        self.history = self.history or []
        opponent_history = opponent.history or []

        # To avoid ZeroDivisionError, check for division by zero
        if len(self.history) == 0:
            return Action.C

        self_recent_actions = self.history[-10:]
        opponent_recent_actions = opponent_history[-10:]

        # Count the number of cooperative and defection actions
        count_c = sum(1 for action in self_recent_actions if action == Action.C)
        count_d = len(self_recent_actions) - count_c

        # Apply the formula to decide the action
        if count_c > 7:
            return Action.C
        elif count_d > 7:
            return Action.D
        else:
            if random.random() < math.exp(2 * (len(self.history) / 200 - 1)):
                return Action.C
            else:
                return Action.D
