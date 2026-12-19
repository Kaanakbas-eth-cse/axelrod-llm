import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_threshold = 0.9  # Probability threshold for cooperation

    def strategy(self, opponent):
        if not self.history:  # First move
            return axelrod.Action.C
        
        # Mirror opponent's last move with a small probability of defecting
        if self._random.random() > self.cooperation_threshold:
            return axelrod.Action.D
        else:
            return opponent.history[-1]
