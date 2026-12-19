import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has a history, use a simple tit-for-tat strategy
        if opponent.history:
            if opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        # If no history, default to cooperating
        else:
            return axelrod.Action.C
