from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        # Randomly cooperate a large percentage of the time,
        # and defect otherwise to punish opponents who have defected frequently
        cooperate_prob = 0.8
        total_rounds = len(self.history) + len(opponent.history)
        self_defects = sum(action == Action.D for action in self.history)
        opponent_defects = sum(action == Action.D for action in opponent.history)

        # Adjust cooperation probability based on the history
        cooperate_prob *= math.exp(-(opponent_defects / total_rounds))
        cooperate_prob *= math.exp(-(self_defects / total_rounds))

        # Use a random number to decide the action
        if self._random.random() < cooperate_prob:
            return Action.C
        else:
            return Action.D
