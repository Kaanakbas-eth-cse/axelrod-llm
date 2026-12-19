from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def strategy(self, opponent):
        def get_freq(actions):
            counts = {Action.C: 0, Action.D: 0}
            for action in actions:
                counts[action] += 1
            return counts

        my_history = get_freq(self.history)
        opp_history = get_freq(opponent.history)

        def prob_opp_defect(freq):
            return freq[Action.D] / (freq[Action.C] + freq[Action.D])

        avg_opp_defect_prob = (sum(prob_opp_defect(freq) for freq in opp_history) / len(opp_history))
        avg_my_cooperate_prob = (my_history[Action.C] / len(self.history))

        cooperate = math.copesquare(avg_opp_defect_prob - avg_my_cooperate_prob)
        return Action.C if cooperate > 0 else Action.D
