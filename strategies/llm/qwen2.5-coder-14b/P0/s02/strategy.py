import axelrod

class LLMStrategy(axelrod.Player):
    name = 'LLMStrategy'

    def strategy(self, opponent):
        if not self.history:  # First move is always cooperate
            return axelrod.Action.C
        if opponent.history[-1] == axelrod.Action.D:  # Retaliatory move
            return axelrod.Action.D
        if self._random.random() < 0.05:  # Small probability of random defection
            return axelrod.Action.D
        return axelrod.Action.C  # Otherwise, continue to cooperate
