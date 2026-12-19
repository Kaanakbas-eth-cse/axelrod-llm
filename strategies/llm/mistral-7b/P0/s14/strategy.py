from axelrod import Player, Action
import random

class LLMStrategy(Player):
    name = "LLM"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        if history_length > 200:
            history_length = 200

        cooperation_count = sum(action == Action.C for action in self.history[-history_length:])
        opponent_cooperation_count = sum(action == Action.C for action in opponent.history[-history_length:])

        if cooperation_count == opponent_cooperation_count:
            return Action.C

        return Action.D if cooperation_count > opponent_cooperation_count else Action.C
