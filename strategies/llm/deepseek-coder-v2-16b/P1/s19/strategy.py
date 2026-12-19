import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Check if the opponent is a copy of this strategy
        if len(opponent.history) > 0 and opponent.history[-1] == opponent.history[0]:
            return axelrod.Action.D
        # If not a copy, cooperate if the opponent has cooperated in the last round
        if opponent.history:
            if opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C
        # Otherwise, defect
        return axelrod.Action.D
