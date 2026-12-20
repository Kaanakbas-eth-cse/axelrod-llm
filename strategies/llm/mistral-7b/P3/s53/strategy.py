from axelrod import Player, Action
import random

class LLMStrategy(Player):
    name = "LLM Corrected"

    def strategy(self, opponent):
        history_len = min(len(self.history), len(opponent.history))

        def average(actions):
            return sum(actions) / len(actions) if len(actions) > 0 else None

        my_average = average([action for round_num, action in enumerate(self.history[-history_len:]) if 0 < round_num < history_len])
        opponent_average = average([action for round_num, action in enumerate(opponent.history[-history_len:]) if 0 < round_num < history_len])

        if my_average is None or opponent_average is None:
            return Action.C

        if (my_average + opponent_average) / 2 < 2.5:
            return Action.C if random.random() < 0.05 else Action.D
        else:
            return Action.D if random.random() < 0.05 else Action.C
