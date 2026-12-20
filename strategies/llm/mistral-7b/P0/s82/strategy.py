from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def strategy(self, opponent):
        def cooperate_probability(history_length):
            return math.exp(-1 * history_length / 100)

        def opponent_cooperation(history):
            return sum(1 for action in history if action == Action.C and opponent.history[-1-i] == Action.C for i in range(len(history)))

        cooperation_history = opponent_cooperation(self.history[-200:])
        cooperation_probability_now = cooperate_probability(len(self.history))

        return Action.C if cooperation_probability_now > self._random.random() else Action.D
