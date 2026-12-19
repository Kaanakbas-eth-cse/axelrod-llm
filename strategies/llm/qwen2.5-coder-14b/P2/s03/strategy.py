import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        if self._random.random() < 0.01:
            return axelrod.Action.D
        return opponent.history[-1]

    def __repr__(self):
        return "LLMStrategy"
