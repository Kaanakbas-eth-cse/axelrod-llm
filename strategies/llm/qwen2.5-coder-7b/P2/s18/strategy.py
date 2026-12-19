import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C
        return opponent.history[-1]
