import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if opponent.history and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        elif len(opponent.history) >= 3 and opponent.history[-1] == axelrod.Action.C and opponent.history[-2] == axelrod.Action.D and opponent.history[-3] == axelrod.Action.D:
            return axelrod.Action.C
        elif len(opponent.history) >= 2 and opponent.history[-1] == axelrod.Action.C and opponent.history[-2] == axelrod.Action.C:
            return axelrod.Action.C
        else:
            return axelrod.Action.C
