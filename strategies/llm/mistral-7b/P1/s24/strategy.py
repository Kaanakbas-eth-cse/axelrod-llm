from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    name = "LLM"

    def strategy(self, opponent):
        self_history = self.history[1:] if self.history else []
        opp_history = opponent.history[1:] if opponent.history else []

        avg_self_cooperation = sum(1 for action in self_history if action == Action.C) / len(self_history) if self_history else 0
        avg_opp_cooperation = sum(1 for action in opp_history if action == Action.C) / len(opp_history) if opp_history else 0

        if avg_self_cooperation > 0.8 and avg_opp_cooperation > 0.8:
            return Action.C
        elif avg_self_cooperation < 0.2 and avg_opp_cooperation < 0.2:
            return Action.D
        else:
            if self._random.random() < 0.5:
                return Action.C
            else:
                return Action.D
