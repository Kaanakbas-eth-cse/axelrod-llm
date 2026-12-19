import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        elif self.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
