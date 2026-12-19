import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_history = [c for c in self.history if c is not None]
        opponent_history = [c for c in opponent.history if c is not None]
        own_cooperations = my_history.count(axelrod.Action.C)
        opponent_cooperations = opponent_history.count(axelrod.Action.C)

        if not my_history or random.random() < 0.05:
            return axelrod.Action.C
        elif len(my_history) < 3:
            return opponent_history[-1]
        elif own_cooperations > opponent_cooperations:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
