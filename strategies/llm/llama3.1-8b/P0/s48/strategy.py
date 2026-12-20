import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Check if opponent cooperated last turn
        if opponent.history and opponent.history[-1] == axelrod.Action.C:
            # If opponent cooperated, cooperate with probability 0.7
            return axelrod.Action.C if self._random.random() < 0.7 else axelrod.Action.D
        # If opponent defected, defect with probability 0.8
        return axelrod.Action.D if self._random.random() < 0.8 else axelrod.Action.C
