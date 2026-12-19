import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) >= 2 and opponent.history[-1] == axelrod.Action.D and opponent.history[-2] == axelrod.Action.D:
            return axelrod.Action.D
        return axelrod.Action.C
