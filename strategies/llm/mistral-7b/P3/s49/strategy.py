from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    def strategy(self, opponent):
        # Choose randomly between cooperate and defect
        history_length = min(len(self.history), len(opponent.history))
        if history_length > 0:
            # If there is past history, consider the last 100 actions
            history_slice = self.history[-100:] + opponent.history[-100:]
            cooperation_frequency = sum(1 for action in history_slice if action == Action.C) / history_length
        else:
            cooperation_frequency = 0.5  # Default to 50% cooperation if there is no history

        # With a probability based on cooperation frequency, choose to cooperate
        if self._random.random() < cooperation_frequency:
            return Action.C
        else:
            return Action.D
