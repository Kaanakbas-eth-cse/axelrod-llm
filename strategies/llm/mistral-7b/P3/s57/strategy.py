from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    name = "LLM_Corrected"
    version = "1.0"

    def strategy(self, opponent):
        self_history = sum(self.history, [None])
        opponent_history = sum(opponent.history, [None])

        def get_freq(hist):
            counts = {Action.C: 0, Action.D: 0}
            for action in hist:
                counts[action] += 1
            return counts

        my_freq = get_freq(self_history[-100:])
        opp_freq = get_freq(opponent_history[-100:])

        cooperate_prob = (3 * my_freq[Action.C] * opp_freq[Action.C] +
                          1 * (my_freq[Action.D] + opp_freq[Action.D])) / (
                            (my_freq[Action.C] + my_freq[Action.D]) *
                            (opp_freq[Action.C] + opp_freq[Action.D]))

        return Action.C if self._random.random() < cooperate_prob else Action.D
