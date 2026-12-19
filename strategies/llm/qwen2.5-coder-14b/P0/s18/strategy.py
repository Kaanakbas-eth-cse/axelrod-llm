import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.random_factor = 0.1  # Probability of random choice

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Cooperate on the first move
        # Randomize the decision with a small probability
        if self._random.random() < self.random_factor:
            return self._random.choice([axelrod.Action.C, axelrod.Action.D])
        # Otherwise, mirror the opponent's last move
        return opponent.history[-1]
