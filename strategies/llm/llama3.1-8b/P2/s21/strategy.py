import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If we haven't played before, cooperate
        if len(opponent.history) == 0:
            return axelrod.Action.C

        # If the opponent has been cooperating, cooperate too
        if opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C

        # Otherwise, defect
        return axelrod.Action.D
