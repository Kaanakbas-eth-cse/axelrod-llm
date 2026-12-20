from axelrod import Action, Player
import math, random, copy

class LLMStrategy(Player):
    """A player that cooperates and retaliates against defection with some probability."""

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        """Return C (cooperate) or D (defect)."""
        history = self.history + opponent.history
        actions = [action for _, action in history]

        if len(set(actions)) == 2 and actions.count('C') > actions.count('D'):
            # If history contains only two actions and the majority is cooperation, cooperate
            return Action.C

        self._random_index = (self._random_index + 1) % len(history)
        self._random = random.Random(history[self._random_index])

        if self._random.random() > 0.8 or (self._random.random() < 0.2 and history[-1] == Action.D):
            # With probability 0.8, cooperate; with probability 0.2, defect against a recent defection
            return Action.C
        else:
            return Action.D
