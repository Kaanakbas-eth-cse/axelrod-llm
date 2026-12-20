from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    name = "LLM Strategy"

    def strategy(self, opponent):
        if not self.history or len(self.history) < 5:
            return Action.C

        cooperative_rounds = sum(1 for round_action in self.history[-5:] if round_action == Action.C)
        opponent_cooperative = sum(1 for round_action in opponent.history[-5:] if round_action == Action.C)

        if cooperative_rounds == 5:
            return Action.C
        if opponent_cooperative == 5 and self._random.random() > 0.5:
            return Action.D
        return Action.C
