from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        self_history = self.history[-50:]
        other_history = opponent.history[-50:]

        # If my last 50 actions were all cooperate, defect for the next 50
        if all([action == Action.C for action in self_history[-50:]]) and math.isqrt(len(self_history)) <= 50:
            return Action.D

        # Cooperate if the opponent cooperated more than defected in the last 50 actions
        if sum([1 for action in other_history[-50:] if action == Action.C]) > sum([1 for action in other_history[-50:] if action == Action.D]):
            return Action.C

        # If the ratio of my cooperate to defect actions in the last 50 is above 0.7, defect
        cooperate_count = sum([1 for action in self_history[-50:] if action == Action.C])
        defect_count = sum([1 for action in self_history[-50:] if action == Action.D])
        if cooperate_count / (cooperate_count + defect_count) > 0.7:
            return Action.D

        # Otherwise, cooperate
        return Action.C
