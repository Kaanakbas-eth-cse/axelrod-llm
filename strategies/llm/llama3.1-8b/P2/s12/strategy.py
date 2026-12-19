import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if self.history and self.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        elif self.history and opponent.history and self.history[-1] == opponent.history[-1]:
            return axelrod.Action.C
        else:
            return axelrod.Action.C
