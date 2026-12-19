import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate on the first move
        if len(self.history) < 5:
            return axelrod.Action.C  # Cooperate for the first 5 rounds
        if len(self.history) >= 5 and all(h == axelrod.Action.C for h in self.history[-5:]):
            return axelrod.Action.C  # Cooperate if last 5 moves were cooperative
        if opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D  # Defect if opponent defected in the last round
        return axelrod.Action.C  # Otherwise, cooperate
