import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has a history, check if it ends with 'D'
        if opponent.history:
            if opponent.history[-1] == axelrod.Action.D:
                # Cooperate if opponent has defected in the previous round
                return axelrod.Action.C
        # Default to defecting
        return axelrod.Action.D
