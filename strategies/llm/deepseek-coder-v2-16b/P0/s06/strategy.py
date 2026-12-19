import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate on the first move
        if opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C  # Tit-for-tat if opponent cooperated last round
        if self._random.random() < 0.1:  # 10% chance to defect if opponent defected last round
            return axelrod.Action.D
        return axelrod.Action.C  # Cooperate otherwise
