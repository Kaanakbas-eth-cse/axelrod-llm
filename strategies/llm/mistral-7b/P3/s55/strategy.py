from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))

        self_actions = [action for action in self.history[-history_length:] if not self._random.random() < 0.05]
        opponent_actions = [action for action in opponent.history[-history_length:] if not self._random.random() < 0.05]

        cooperation = sum(action == Action.C for action in self_actions)
        opponent_cooperation = sum(action == Action.C for action in opponent_actions)

        if cooperation > len(self_actions) // 2 and opponent_cooperation > len(opponent_actions) // 2:
            return Action.C

        return Action.D
