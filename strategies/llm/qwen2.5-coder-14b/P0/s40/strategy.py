import axelrod

class LLMStrategy(axelrod.Player):
    """A strategy based on analyzing past interactions and predicting opponent's behavior."""

    def __init__(self):
        super().__init__()
        self.cooperation_count = 0
        self.defection_count = 0

    def strategy(self, opponent):
        """Determine the next move based on the opponent's past behavior."""
        if not self.history:
            return axelrod.Action.C  # Cooperate on the first move

        # Calculate the ratio of cooperation to defection
        total_interactions = len(self.history)
        cooperation_ratio = self.cooperation_count / total_interactions
        defection_ratio = self.defection_count / total_interactions

        # Decide the next move based on a simple threshold
        if cooperation_ratio > defection_ratio:
            return axelrod.Action.C  # Cooperate if they have cooperated more
        else:
            return axelrod.Action.D  # Defect if they have defected more
