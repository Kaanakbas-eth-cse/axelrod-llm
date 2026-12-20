import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate with the first opponent
        if opponent.history and opponent.history[-1] == axelrod.Action.C:
            return self._random.choice([axelrod.Action.C, axelrod.Action.D])  # Mirror or defect probabilistically
        else:
            return axelrod.Action.D  # Defect if opponent defects
