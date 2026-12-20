import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Start with cooperation
        if opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C  # Cooperate if the opponent cooperated
        else:
            # Defect with a probability of 0.1 if the opponent defected
            if self._random.random() < 0.1:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
