import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        elif opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D if self._random.random() < 0.1 else axelrod.Action.C
        else:
            return opponent.history[-1]
