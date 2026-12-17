import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        if opponent.history[-1] == axl.Action.D:
            return axl.Action.D
        if self.history[-1] == axl.Action.D:
            if self._random.random() < 0.1:
                return axl.Action.C
            else:
                return axl.Action.D
        return axl.Action.C
