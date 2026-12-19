import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:  # If opponent has no history, return cooperate
            return axelrod.Action.C
        if opponent.cooperations < opponent.defections:
            return axelrod.Action.D  # If opponent has defected more, defect in return
        return axelrod.Action.C  # Otherwise, cooperate
