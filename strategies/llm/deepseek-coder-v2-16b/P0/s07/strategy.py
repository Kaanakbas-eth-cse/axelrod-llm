import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has defected in the past, defect; otherwise, cooperate.
        if opponent.history and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
