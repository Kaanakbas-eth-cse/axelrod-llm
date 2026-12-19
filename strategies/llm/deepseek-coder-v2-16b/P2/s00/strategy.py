import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate in the first round
        if opponent.history[-1] == axelrod.Action.C:
            if self._random.random() < 0.8:  # 80% chance to cooperate
                return axelrod.Action.C
        return axelrod.Action.D  # Default to defect if not cooperating
