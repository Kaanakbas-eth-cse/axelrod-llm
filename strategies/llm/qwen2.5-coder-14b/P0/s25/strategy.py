import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_threshold = 0.6  # Threshold to determine if opponent is cooperative

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Cooperate on the first move

        # Calculate the ratio of cooperation in the opponent's history
        cooperation_ratio = opponent.history.count(axelrod.Action.C) / len(opponent.history)

        # Decide action based on cooperation ratio
        if cooperation_ratio > self.cooperation_threshold:
            return axelrod.Action.C  # Cooperate if opponent is cooperative
        else:
            return axelrod.Action.D  # Defect if opponent is not cooperative
