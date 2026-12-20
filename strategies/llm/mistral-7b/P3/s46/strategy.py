from axelrod import Player, Action
import random

class LLMStrategy(Player):
    name = "LLM Strategy"

    def __init__(self, deterministic=False):
        super().__init__(deterministic=deterministic)

    def strategy(self, opponent):
        history = self.history + opponent.history
        action_count = len(history)

        if action_count < 200:
            if self._random.random() < 0.05:
                history[-1] = Action.flip(history[-1])

            if action_count <= 50:
                return Action.C

            # Past 50 rounds, analyze recent actions
            recent_actions = history[-50:]
            cooperation = sum(1 for action in recent_actions if action == Action.C)

            if cooperation >= 36:
                return Action.C
            elif cooperation >= 30:
                return Action.D if self._random.random() < 0.7 else Action.C
            else:
                return Action.D if self._random.random() < 0.8 else Action.C
