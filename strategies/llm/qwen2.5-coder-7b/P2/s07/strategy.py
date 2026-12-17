import axelrod as axl
import random

class LLMStrategy(axl.Player):
    def __init__(self):
        super(LLMStrategy, self).__init__()
        self.cooperate_probability = 0.9

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C  # Start with cooperation

        # Calculate the probability of cooperating based on opponent's previous actions
        opponent_defect_rate = sum(1 for action in opponent.history if action == axl.Action.D) / len(opponent.history)
        self.cooperate_probability = 0.1 + 0.8 * (1 - opponent_defect_rate)

        # Make the decision based on the calculated probability
        if self._random.random() < self.cooperate_probability:
            return axl.Action.C
        else:
            return axl.Action.D
