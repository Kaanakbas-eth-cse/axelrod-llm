import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.name = "LLMStrategy"
        self.strategy_description = "A strategy based on a large language model analysis."
    
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        if len(self.history) < 20:
            return axelrod.Action.C  # Cooperate in the first 20 rounds to build a history
        if len([i for i in opponent.history[-10:] if i == axelrod.Action.D]) > 6:
            return axelrod.Action.D  # Defect if the opponent has defected in the last 10 rounds more than 6 times
        if len([i for i in self.history[-10:] if i == axelrod.Action.D]) > 6:
            return axelrod.Action.C  # Cooperate if I have defected in the last 10 rounds more than 6 times
        if self._random.random() < 0.1:
            return axelrod.Action.D  # Randomly defect with a small probability
        return axelrod.Action.C  # Otherwise, cooperate
