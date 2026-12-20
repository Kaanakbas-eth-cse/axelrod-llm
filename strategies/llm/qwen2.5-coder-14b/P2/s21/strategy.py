import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Start with cooperation
        if opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C  # Continue cooperation if opponent cooperates
        else:
            # Randomly decide to defect or continue cooperating to avoid repetitive cycles
            return axelrod.Action.D if self._random.random() < 0.5 else axelrod.Action.C

    def __repr__(self):
        return "LLMStrategy"
