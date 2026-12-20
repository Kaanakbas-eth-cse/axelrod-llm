import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not opponent.history:  # If this is the first round, cooperate
            return axl.Action.C
        if opponent.defections > 0:  # If opponent has defected, increase the probability of defecting
            return axl.Action.D if self._random.random() > 0.5 else axl.Action.C
        else:  # If opponent has cooperated, increase the probability of cooperating
            return axl.Action.C if self._random.random() > 0.2 else axl.Action.D
