import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        if axelrod.Action.D in opponent.history:
            return axelrod.Action.D
        return axelrod.Action.C
