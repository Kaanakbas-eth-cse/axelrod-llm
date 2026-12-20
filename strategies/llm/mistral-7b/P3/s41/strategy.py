from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        self._history = self.history[-200:]
        self._opponent_history = opponent.history[-200:]

        random_flip = self._random.random()

        # if no past actions, always cooperate
        if len(self._history) == 0:
            return Action.C

        # calculate mean actions of self and opponent
        my_mean = sum(self._history[-100:]) / 100
        opp_mean = sum(self._opponent_history[-100:]) / 100

        # adjust means based on random flips
        my_mean += (random_flip - 0.05) * 2
        opp_mean += (random_flip - 0.05) * 2

        # cooperate if means are close, defect otherwise
        if abs(my_mean - opp_mean) > 0.1:
            return Action.D
        else:
            return Action.C
