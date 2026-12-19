import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has defected in the previous round, defect.
        if opponent.history[-1:] == [axelrod.Action.D]:
            return axelrod.Action.D
        # Otherwise, cooperate.
        else:
            return axelrod.Action.C
