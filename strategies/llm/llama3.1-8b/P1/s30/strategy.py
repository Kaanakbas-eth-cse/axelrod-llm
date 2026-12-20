import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) < 2:
            return axelrod.Action.C
        else:
            if opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
