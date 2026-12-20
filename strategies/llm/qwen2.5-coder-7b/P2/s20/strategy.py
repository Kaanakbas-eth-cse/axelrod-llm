import axelrod

class LLMStrategy(axelrod.Player):
    name = "Tit For Tat"

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        else:
            return opponent.history[-1]
