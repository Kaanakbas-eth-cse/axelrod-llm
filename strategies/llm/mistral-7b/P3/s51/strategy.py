from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        self._history = self.history + [Action.C if action is None else action for action in self._history]
        opponent_history = [action for round_, action in enumerate(opponent.history) if round_ % 200 == self.current_round]

        if len(opponent_history) < 200 or self.current_round == 0:
            return Action.C

        cooperate_count = sum(1 for _ in zip(opponent_history, self._history) if _[0] == _[1] == Action.C)
        defect_count = sum(1 for _ in zip(opponent_history, self._history) if _[0] == Action.D)

        if cooperate_count > defect_count:
            return Action.C

        return Action.D
