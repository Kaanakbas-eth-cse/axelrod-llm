from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        history_length = min(200, len(self.history) + len(opponent.history))
        self_actions = [action for action in self.history[-history_length:] if action == Action.C]
        opponent_actions = [action for action in opponent.history[-history_length:] if action == Action.C]
        cooperation_rate = len(self_actions) / history_length if self_actions else 0
        cooperation_rate += len(opponent_actions) / history_length if opponent_actions else 0
        cooperation_rate /= 2
        return Action.C if cooperation_rate > 0.7 else Action.D
