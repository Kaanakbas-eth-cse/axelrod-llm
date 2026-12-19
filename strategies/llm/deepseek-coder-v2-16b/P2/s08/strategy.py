import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        if opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        else:
            if self._random.random() < 0.5:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
