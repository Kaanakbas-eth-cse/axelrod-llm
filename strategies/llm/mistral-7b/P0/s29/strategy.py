from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history), 200)

        def average(lst):
            return sum(lst) / len(lst)

        self_averages = [average([action for action, _ in self.history[-history_length:]])
                          for _ in range(history_length)]

        opponent_averages = [average([action for action, _ in opponent.history[-history_length:]])
                              for _ in range(history_length)]

        cooperate = (self_averages[-1] + opponent_averages[-1]) / 2 >= 0.5

        return Action.C if cooperate else Action.D
