from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):

    name = "LLM Corrected"
    version = "1.0"

    def strategy(self, opponent):
        # Defines the Tit For Tat strategy with a small randomness component.
        # If the opponent has been cooperating, cooperate. If the opponent has
        # ever defected, defect once, then return to cooperating.
        # Introduce a small randomness to prevent getting stuck indefinitely.

        history = self.history + opponent.history
        if len(history) > 20:
            history = history[-20:]

        my_actions, opponent_actions = zip(*history)
        my_cooperate = sum(my_actions == Action.C)
        opponent_cooperate = sum(opponent_actions == Action.C)

        if my_cooperate == opponent_cooperate == len(history):
            return Action.C

        if any(opponent_action == Action.D for opponent_action in opponent_actions):
            return Action.D if self._random.random() < 0.1 else Action.C

        return Action.C
