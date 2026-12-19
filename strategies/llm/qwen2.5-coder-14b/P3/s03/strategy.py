import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        # Check the last two actions to account for random flips
        if opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        elif len(opponent.history) > 1 and opponent.history[-2] == axelrod.Action.D:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
