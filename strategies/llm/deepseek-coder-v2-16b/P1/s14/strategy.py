import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has cooperated in the previous round, cooperate
        if opponent.history and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        # Otherwise, defect
        else:
            return axelrod.Action.D
