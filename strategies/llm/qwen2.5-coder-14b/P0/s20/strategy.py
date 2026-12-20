import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.threshold = 0.3  # Defection rate threshold for switching from cooperate to defect

    def strategy(self, opponent):
        if not self.history:  # First move, always cooperate
            return axelrod.Action.C

        # Calculate the defection rate of the opponent
        opponent_defections = sum(1 for move in opponent.history if move == axelrod.Action.D)
        defection_rate = opponent_defections / len(opponent.history)

        # Switch strategy based on opponent's defection rate
        if defection_rate > self.threshold:
            return axelrod.Action.D  # Defect if opponent defects too often
        else:
            return axelrod.Action.C  # Cooperate otherwise

    def reset(self):
        super().reset()
        self.threshold = 0.3  # Reset threshold on reset
