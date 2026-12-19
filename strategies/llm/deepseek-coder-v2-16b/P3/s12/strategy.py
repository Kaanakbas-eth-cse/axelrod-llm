import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move

        # Flip a coin with a 5% chance of heads (defect)
        if self._random.random() < 0.05:
            return axelrod.Action.D if self.history[-1] == axelrod.Action.C else axelrod.Action.C

        # If no flip, use TitForTat strategy
        if len(opponent.history) > 0:
            last_opponent_move = opponent.history[-1]
            if last_opponent_move == axelrod.Action.C:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:
            return axelrod.Action.C  # If opponent has not moved yet, cooperate
