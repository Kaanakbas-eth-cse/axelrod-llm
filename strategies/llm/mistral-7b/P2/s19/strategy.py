from axelrod import Player, Action
from math import ceil
from random import Uniform

class LLMStrategy(Player):
    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        history_length = int(ceil(200 / len(self.history)))
        self_coop = sum(action == Action.C for action in self.history[-history_length:])
        opp_coop = sum(action == Action.C for action in opponent.history[-history_length:])

        def similarity(a, b):
            return max(0, min(1, (a + b) / (len(a) + len(b))))

        similarity_self = similarity(self_coop, self._history_coop)
        similarity_opp = similarity(opp_coop, opponent._history_coop)

        # Cooperate more often with similar opponents
        cooperation_threshold = self._random.uniform(0, 1)
        return Action.C if cooperation_threshold < min(similarity_self, similarity_opp) else Action.D
