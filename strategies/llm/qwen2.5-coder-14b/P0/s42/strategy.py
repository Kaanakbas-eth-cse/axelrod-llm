import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Start with cooperation
        if opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C  # Mirror cooperation
        if opponent.history[-1] == axelrod.Action.D:
            if len(self.history) < 2 or self.history[-1] == axelrod.Action.D:
                return axelrod.Action.D  # Continue defection if opponent defected twice in a row
            if self._random.random() < 0.1:
                return axelrod.Action.C  # Occasionally forgive
            return axelrod.Action.D  # Mirror defection

    def reset(self):
        super().reset()
