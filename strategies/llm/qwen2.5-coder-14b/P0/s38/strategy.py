import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_threshold = 10  # Number of consecutive defections before retaliating
        self.retaliation_rounds = 3  # Number of rounds to retaliate after being defected upon consecutively
        self.retaliation_count = 0  # Counter for retaliation rounds

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Always cooperate on the first move

        # Check if the opponent has defected consecutively
        if opponent.history[-1] == axelrod.Action.D:
            if self.retaliation_count < self.retaliation_rounds:
                self.retaliation_count += 1
                return axelrod.Action.D
            else:
                self.retaliation_count = 0
                return opponent.history[-1]  # Mirror the opponent's last move
        else:
            # Randomly defect with a small probability to maintain unpredictability
            if self._random.random() < 0.05:
                return axelrod.Action.D
            else:
                return opponent.history[-1]  # Mirror the opponent's last move

    def reset(self):
        super().reset()
        self.retaliation_count = 0
