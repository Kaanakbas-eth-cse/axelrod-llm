from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        self_actions = [action for _, action in self.history[-history_length:]]
        opponent_actions = [action for _, action in opponent.history[-history_length:]]

        cooperation_count = sum(1 for a in self_actions if a == Action.C)
        opponent_cooperation_count = sum(1 for a in opponent_actions if a == Action.C)

        if cooperation_count == len(self_actions):
            if opponent_cooperation_count > len(opponent_actions) // 2:
                return Action.D
            else:
                return Action.C
        else:
            if opponent_cooperation_count == len(opponent_actions):
                return Action.C
            else:
                flip_chance = self._random.random()
                return Action.C if flip_chance < 0.05 else Action.D
