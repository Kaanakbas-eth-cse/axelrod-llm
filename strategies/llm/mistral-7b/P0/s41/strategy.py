from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        self_history = self.history[-100:]
        opp_history = opponent.history[-100:]

        # Count the number of times each player has cooperated in the last 100 moves
        self_coop_count = sum(action == Action.C for action in self_history)
        opp_coop_count = sum(action == Action.C for action in opp_history)

        # If both players have cooperated at least 60 times in the last 100 moves, always cooperate
        if self_coop_count >= 60 and opp_coop_count >= 60:
            return Action.C

        # Otherwise, cooperate with probability 0.6 and defect with probability 0.4, and randomly defect once to avoid getting trapped in a cooperation cycle
        if self._random.random() < 0.6 or self._random.random() < 0.4 and self_coop_count < 60:
            return Action.C
        else:
            return Action.D
