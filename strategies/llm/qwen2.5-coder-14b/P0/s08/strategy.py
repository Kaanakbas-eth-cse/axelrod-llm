import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_threshold = 0.3  # Probability threshold for cooperation

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Start with cooperation
        if self._random.random() < self.cooperation_threshold:
            return axelrod.Action.C  # Cooperate with a certain probability
        else:
            return opponent.history[-1]  # Mirror the opponent's last action

    def reset(self):
        super().reset()
        self.cooperation_threshold = 0.3  # Reset the cooperation threshold
