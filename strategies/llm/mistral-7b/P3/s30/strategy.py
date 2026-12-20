from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM Corrected"
    version = "1.0"

    def strategy(self, opponent):
        history_len = min(len(self.history), len(opponent.history))
        past_actions = self.history[-history_len:] + opponent.history[-history_len:]
        if len(set(past_actions)) == 1:
            action = past_actions[-1]
        elif any(math.isclose(self._random.random(), 0.8,) for _ in past_actions):
            action = Action.D
        else:
            action = Action.C
        return action
