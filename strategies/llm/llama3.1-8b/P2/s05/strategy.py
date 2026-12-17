import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or self.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        else:
            return opponent.history[-1]
