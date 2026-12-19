import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        elif self._random.random() < 0.05:
            return axl.Action.D
        else:
            return opponent.history[-1]
