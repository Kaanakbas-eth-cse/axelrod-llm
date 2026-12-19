import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent's history is not available, default to cooperate
        if not hasattr(opponent, 'history'):
            return axelrod.Action.C

        # If this is the first round, cooperate
        if len(self.history) == 0:
            return axelrod.Action.C

        # If the opponent has cooperated more than defected in the past, cooperate
        if opponent.history.count('C') > opponent.history.count('D'):
            return axelrod.Action.C
        else:
            return axelrod.Action.D
