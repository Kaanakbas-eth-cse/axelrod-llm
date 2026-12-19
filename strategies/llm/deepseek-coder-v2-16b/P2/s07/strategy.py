import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has a history, use TitForTat
        if opponent.history:
            if opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        # If no history, cooperate to start
        return axelrod.Action.C
