import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Check if the action is flipped by mistake
        flip_probability = 0.05
        if self._random.random() < flip_probability:
            return axelrod.Action.C if opponent.history[-1] == axelrod.Action.D else axelrod.Action.D
        
        # If no flip, use a simple tit-for-tat strategy
        if not opponent.history:
            return axelrod.Action.C
        else:
            return opponent.history[-1]
