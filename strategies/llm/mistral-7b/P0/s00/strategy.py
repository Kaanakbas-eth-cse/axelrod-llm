from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    name = "LLM Corrected"

    def strategy(self, opponent):
        self_history = [action for action in self.history if action is Action.C]
        opponent_history = [action for action in opponent.history if action is Action.C]

        if not self_history and not opponent_history:
            # random action for first round
            return self._random.random() > 0.5 and Action.C or Action.D

        num_matches = len(self_history) + len(opponent_history)
        avg_self_coop = sum(self_history) / num_matches if num_matches else 0
        avg_opponent_coop = sum(opponent_history) / num_matches if num_matches else 0

        # cooperate more if the opponent has cooperated more in the past
        cooperate_probability = avg_opponent_coop / (avg_opponent_coop + avg_self_coop)

        return self._random.random() > cooperate_probability and Action.C or Action.D
