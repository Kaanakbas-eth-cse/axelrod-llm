import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        if opponent.defections > opponent.cooperations:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
