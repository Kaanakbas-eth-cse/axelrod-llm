import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        if self.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        if len(opponent.history) > 1 and opponent.history[-2:] == [axelrod.Action.C, axelrod.Action.C]:
            return axelrod.Action.D
        return axelrod.Action.C
