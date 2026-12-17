import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history or opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
