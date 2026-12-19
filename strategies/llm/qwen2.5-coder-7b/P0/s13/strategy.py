import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Always cooperate initially
        if not self.history:
            return axelrod.Action.C
        # If opponent has defected more than cooperated in the past, defect
        if opponent.defections > opponent.cooperations:
            return axelrod.Action.D
        # Otherwise, cooperate
        return axelrod.Action.C
