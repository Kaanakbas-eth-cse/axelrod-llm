import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history or opponent.history[-1] == 'C':
            return axelrod.Action.C
        return axelrod.Action.D
