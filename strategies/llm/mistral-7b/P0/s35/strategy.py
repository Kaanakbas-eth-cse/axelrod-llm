from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    name = "LLM Strategy"

    def strategy(self, opponent):
        self._history = self.history
        opponent_actions = [action for action in opponent.history]

        if len(opponent_actions) < 200:
            return Action.C

        self_actions = [action for action in self._history]
        if len(self_actions) < 200:
            return Action.C

        last_200_opponent_actions = opponent_actions[-200:]
        last_200_self_actions = self_actions[-200:]

        opponent_cooperates = sum(1 for action in last_200_opponent_actions if action == Action.C)
        self_cooperates = sum(1 for action in last_200_self_actions if action == Action.C)

        if self_cooperates > opponent_cooperates:
            return Action.C
        elif self_cooperates < opponent_cooperates:
            return Action.D
        else:
            # Tie-break: choose randomly
            if self._random.random() < 0.5:
                return Action.C
            else:
                return Action.D
