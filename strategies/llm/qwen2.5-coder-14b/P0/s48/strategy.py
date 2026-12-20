import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        else:
            return opponent.history[-1]
