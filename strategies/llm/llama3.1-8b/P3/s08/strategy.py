import axelrod as ax
import math

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Probability of flipping by mistake
        flip_prob = 0.05

        # Get the opponent's last observed action
        if opponent.history:
            last_opponent_action = opponent.history[-1]
        else:
            last_opponent_action = None

        # If the opponent has never cooperated, defect
        if last_opponent_action is None or last_opponent_action == ax.Action.D:
            return ax.Action.D

        # If the opponent has always cooperated, cooperate
        if len(opponent.history) == len(self.history) and all(
            a == b == ax.Action.C for a, b in zip(opponent.history, self.history)
        ):
            return ax.Action.C

        # If the opponent has cooperated in the last round, defect
        if opponent.history and opponent.history[-1] == ax.Action.C:
            return ax.Action.D

        # Otherwise, play mixed strategy
        coop_prob = 1 / (len(opponent.history) + 1)
        return ax.Action.C if self._random.random() < coop_prob else ax.Action.D
