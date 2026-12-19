import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        if self._random.random() < 0.05:
            return axelrod.Action.D
        return opponent.history[-1]

    def reset(self):
        super().reset()
